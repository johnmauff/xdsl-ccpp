! xdsl_ccpp's copy of ccpp_framework's src/ccpp_scheme_utils.F90 (CAM-SIMA's
! submodule, commit 32f54e6), extended -- ccpp_framework code paths unchanged:
! - ccpp_initialize_constituent_ptr (what --capgen-api caps, e.g. CAM-SIMA's,
!   call): every lookup then runs ccpp_framework's code exactly, through the
!   constituents object's hash table.
! - ccpp_scheme_utils_set_constituents (what the other caps call, e.g. the
!   examples): lookups search the given properties array, case-insensitively,
!   as before; an unknown name gives int_unassigned and no error.
! Before either is called, a lookup takes the second path (int_unassigned,
! no error) where ccpp_framework reports "module not initialized".
module ccpp_scheme_utils

  ! Module of utilities available to CCPP schemes

  use ccpp_constituent_prop_mod, only: ccpp_model_constituents_t, &
      int_unassigned, to_lower
  use ccpp_constituent_prop_mod, only: ccpp_constituent_prop_ptr_t

  implicit none
  private

  !! Public interfaces
  public :: ccpp_initialize_constituent_ptr ! Used by framework to initialize
  public :: ccpp_constituent_index ! Lookup index constituent by name
  public :: ccpp_constituent_indices ! Lookup indices of consitutents by name
  public :: ccpp_scheme_utils_set_constituents ! Used by non-capgen-API caps

  !! Private module variables & interfaces

  ! initialized set to .true. once hash table pointer is initialized
  logical :: initialized = .false.
  type(ccpp_model_constituents_t), pointer :: constituent_obj => null()

  private :: check_initialization
  private :: status_ok

  ! Constituent properties from ccpp_scheme_utils_set_constituents
  type(ccpp_constituent_prop_ptr_t), allocatable :: lc_constituents(:)
  private :: lc_constituent_index

contains

  subroutine check_initialization(caller, errcode, errmsg)
    ! Dummy arguments
    character(len=*), intent(in) :: caller
    integer, optional, intent(out) :: errcode
    character(len=*), optional, intent(out) :: errmsg

    if (initialized) then
      if (present(errcode)) then
        errcode = 0
      end if
      if (present(errmsg)) then
        errmsg = ''
      end if
    else
      if (present(errcode)) then
        errcode = 1
      end if
      if (present(errmsg)) then
        errmsg = trim(caller) // ' FAILED, module not initialized'
      end if
    end if
  end subroutine check_initialization

  logical function status_ok(errcode)
    ! Dummy argument
    integer, optional, intent(in) :: errcode

    if (present(errcode)) then
      status_ok = (errcode == 0) .and. initialized
    else
      status_ok = initialized
    end if

  end function status_ok

  subroutine ccpp_initialize_constituent_ptr(const_obj)
    ! Dummy arguments
    type(ccpp_model_constituents_t), pointer, intent(in) :: const_obj

    if (.not. initialized) then
      constituent_obj => const_obj
      initialized = .true.
    end if
  end subroutine ccpp_initialize_constituent_ptr

  subroutine ccpp_constituent_index(standard_name, const_index, errcode, errmsg)
    ! Dummy arguments
    character(len=*), intent(in) :: standard_name
    integer, intent(out) :: const_index
    integer, optional, intent(out) :: errcode
    character(len=*), optional, intent(out) :: errmsg

    ! Local variable
    character(len=*), parameter :: subname = 'ccpp_constituent_index'

    if (.not. initialized) then
      ! ccpp_scheme_utils_set_constituents path
      const_index = lc_constituent_index(standard_name)
      if (present(errcode)) errcode = 0
      if (present(errmsg)) errmsg = ''
      return
    end if
    call check_initialization(caller=subname, errcode=errcode, errmsg=errmsg)
    if (status_ok(errcode)) then
      call constituent_obj%const_index(const_index, to_lower(standard_name), &
          errcode, errmsg)
    else
      const_index = int_unassigned
    end if
  end subroutine ccpp_constituent_index

  subroutine ccpp_constituent_indices(standard_names, const_inds, errcode, errmsg)
    ! Dummy arguments
    character(len=*), intent(in) :: standard_names(:)
    integer, intent(out) :: const_inds(:)
    integer, optional, intent(out) :: errcode
    character(len=*), optional, intent(out) :: errmsg

    ! Local variables
    integer :: indx
    character(len=*), parameter :: subname = 'ccpp_constituent_indices'

    const_inds = int_unassigned
    if (.not. initialized) then
      ! ccpp_scheme_utils_set_constituents path
      do indx = 1, min(size(standard_names), size(const_inds))
        const_inds(indx) = lc_constituent_index(standard_names(indx))
      end do
      if (present(errcode)) errcode = 0
      if (present(errmsg)) errmsg = ''
      return
    end if
    call check_initialization(caller=subname, errcode=errcode, errmsg=errmsg)
    if (status_ok(errcode)) then
      if (size(const_inds) < size(standard_names)) then
        errcode = 1
        write(errmsg, '(3a)') subname, ": const_inds array too small. ", &
            "Must be greater than or equal to the size of standard_names"
      else
        do indx = 1, size(standard_names)
          ! For each std name in <standard_names>, find the const. index
          call constituent_obj%const_index(const_inds(indx), &
              to_lower(standard_names(indx)), errcode, errmsg)
          if (errcode /= 0) then
            exit
          end if
        end do
      end if
    end if
  end subroutine ccpp_constituent_indices

  subroutine ccpp_scheme_utils_set_constituents(all_consts)
    ! Keep a copy of the constituent properties for lookups by name
    ! (caps not generated with the capgen API)
    type(ccpp_constituent_prop_ptr_t), intent(in) :: all_consts(:)

    if (allocated(lc_constituents)) deallocate(lc_constituents)
    allocate(lc_constituents(size(all_consts)))
    lc_constituents = all_consts
  end subroutine ccpp_scheme_utils_set_constituents

  integer function lc_constituent_index(std_name)
    ! Index of <std_name> in lc_constituents, case-insensitive, or
    ! int_unassigned
    character(len=*), intent(in) :: std_name
    integer :: i
    character(len=256) :: lc_std_name

    lc_constituent_index = int_unassigned
    if (.not. allocated(lc_constituents)) return
    do i = 1, size(lc_constituents)
      call lc_constituents(i)%standard_name(lc_std_name)
      if (to_lower(trim(lc_std_name)) == to_lower(trim(std_name))) then
        lc_constituent_index = i
        return
      end if
    end do
  end function lc_constituent_index

end module ccpp_scheme_utils
