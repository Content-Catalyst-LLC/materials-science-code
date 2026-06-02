program diffusion_step
  implicit none

  integer, parameter :: n = 21, steps = 80
  real(8), parameter :: alpha = 0.25d0
  real(8) :: c(n), newc(n)
  integer :: i, step

  c = 0.0d0
  c(1) = 1.0d0

  do step = 1, steps
     newc = c
     do i = 2, n - 1
        newc(i) = c(i) + alpha * (c(i-1) - 2.0d0*c(i) + c(i+1))
     end do
     newc(1) = 1.0d0
     newc(n) = newc(n-1)
     c = newc
  end do

  print *, "node,concentration"
  do i = 1, n
     print *, i, c(i)
  end do
end program diffusion_step
