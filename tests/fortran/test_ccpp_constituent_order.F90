! Standalone test for the constituent numbering of
! ccpp_model_constituents_t%lock_table (BACKLOG constituent-order-deterministic):
! constituents are numbered in the order they were added (new_field),
! advected ones first, independent of the hash-table size and of other,
! unrelated constituents. Before, the numbering followed hash-bucket order,
! so adding an aerosol could reorder the water species (SE answers changed
! by roundoff, xdsl176g-xdsl178g).
!
! Run from this directory (no netcdf needed), e.g. `module load gcc`:
!   S=../../xdsl_ccpp/framework_src
!   gfortran -ffree-line-length-none -o test_ccpp_constituent_order \
!       ccpp_kinds.F90 $S/ccpp_hashable.F90 $S/ccpp_hash_table.F90 \
!       $S/ccpp_constituent_prop_mod.F90 test_ccpp_constituent_order.F90
!   ./test_ccpp_constituent_order
!
! Exits 0 and prints "ALL TESTS PASSED" on success, 1 otherwise.
program test_ccpp_constituent_order
  use ccpp_constituent_prop_mod, only: ccpp_model_constituents_t, &
                                       ccpp_constituent_properties_t

  implicit none

  character(len=*), parameter :: wv = &
       'water_vapor_mixing_ratio_wrt_moist_air_and_condensed_water'
  character(len=*), parameter :: liq = &
       'cloud_liquid_water_mixing_ratio_wrt_moist_air_and_condensed_water'
  character(len=*), parameter :: ice = &
       'cloud_ice_mixing_ratio_wrt_moist_air_and_condensed_water'
  character(len=*), parameter :: o3 = 'ozone_volume_mixing_ratio'
  character(len=*), parameter :: so4 = 'sulfate_mass_mixing_ratio'
  character(len=*), parameter :: tt = 'test_tracer_mixing_ratio'
  character(len=*), parameter :: volc = 'volcanic_aerosol_mass_mixing_ratio'

  ! One constituents object per case. The hash table keeps pointers to the
  ! added properties (as the generated cap's persistent arrays), and reset
  ! deallocates through them, so properties live in a persistent pool and
  ! no object is reset after locking.
  type(ccpp_model_constituents_t), target :: objs(5)
  type(ccpp_model_constituents_t), pointer :: consts
  type(ccpp_constituent_properties_t), target :: pool(40)
  integer :: n_pool = 0
  integer :: n_failed, isize
  integer, parameter :: table_sizes(3) = [5, 17, 400]

  n_failed = 0

  ! 1. Advected constituents first, each group in the order added; the
  !    same numbering for very different hash-table sizes.
  do isize = 1, size(table_sizes)
    consts => objs(isize)
    call consts%initialize_table(table_sizes(isize))
    call add(o3, .false.)
    call add(wv, .true.)
    call add(liq, .true.)
    call add(so4, .false.)
    call add(ice, .true.)
    call lock('case 1')
    call check_index(wv, 1, 'case 1')
    call check_index(liq, 2, 'case 1')
    call check_index(ice, 3, 'case 1')
    call check_index(o3, 4, 'case 1')
    call check_index(so4, 5, 'case 1')
    call check(consts%num_advected_vars == 3, 'case 1 num_advected_vars')
  end do

  ! 2. Unrelated constituents added before and after (an advected test
  !    tracer, a volcanic aerosol) do not move the water species relative
  !    to each other; a repeated, identical add is ignored.
  consts => objs(4)
  call consts%initialize_table(9)
  call add(volc, .false.)
  call add(wv, .true.)
  call add(liq, .true.)
  call add(wv, .true.)
  call add(ice, .true.)
  call add(tt, .true.)
  call add(o3, .false.)
  call lock('case 2')
  call check_index(wv, 1, 'case 2')
  call check_index(liq, 2, 'case 2')
  call check_index(ice, 3, 'case 2')
  call check_index(tt, 4, 'case 2')
  call check_index(volc, 5, 'case 2')
  call check_index(o3, 6, 'case 2')
  call check(consts%num_advected_vars == 4, 'case 2 num_advected_vars')

  ! 3. A different order of adds gives that order.
  consts => objs(5)
  call consts%initialize_table(3)
  call add(ice, .true.)
  call add(wv, .true.)
  call add(liq, .true.)
  call lock('case 3')
  call check_index(ice, 1, 'case 3')
  call check_index(wv, 2, 'case 3')
  call check_index(liq, 3, 'case 3')

  if (n_failed == 0) then
    write(*,*) 'ALL TESTS PASSED'
  else
    write(*,*) n_failed, ' TEST(S) FAILED'
    error stop 1
  end if

contains

  subroutine add(std_name, advected)
    character(len=*), intent(in) :: std_name
    logical, intent(in) :: advected
    integer :: ec
    character(len=512) :: em
    n_pool = n_pool + 1
    call pool(n_pool)%instantiate(std_name=std_name, long_name=std_name, &
         diag_name=std_name(1:8), units='kg kg-1', &
         vertical_dim='vertical_layer_dimension', advected=advected, &
         errcode=ec, errmsg=em)
    call check(ec == 0, 'instantiate ' // std_name)
    call consts%new_field(pool(n_pool), errcode=ec, errmsg=em)
    call check(ec == 0, 'new_field ' // std_name // ': ' // trim(em))
  end subroutine add

  subroutine lock(what)
    character(len=*), intent(in) :: what
    integer :: ec
    character(len=512) :: em
    call consts%lock_table(errcode=ec, errmsg=em)
    call check(ec == 0, what // ' lock_table: ' // trim(em))
  end subroutine lock

  subroutine check_index(std_name, expected, what)
    character(len=*), intent(in) :: std_name, what
    integer, intent(in) :: expected
    integer :: idx, ec
    character(len=512) :: em
    call consts%const_index(idx, std_name, errcode=ec, errmsg=em)
    if (idx /= expected .or. ec /= 0) then
      write(*,*) 'FAIL: ', what, ' ', std_name, ' index ', idx, &
           ' expected ', expected, ' ', trim(em)
      n_failed = n_failed + 1
    end if
  end subroutine check_index

  subroutine check(ok, what)
    logical, intent(in) :: ok
    character(len=*), intent(in) :: what
    if (.not. ok) then
      write(*,*) 'FAIL: ', what
      n_failed = n_failed + 1
    end if
  end subroutine check

end program test_ccpp_constituent_order
