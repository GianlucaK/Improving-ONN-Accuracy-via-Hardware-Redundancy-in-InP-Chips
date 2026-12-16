# Procedures defined here can be called from parameter expressions
# MyParameter = !"calcValue {Angle}"
#proc calcValue {angle} {
#  set sum 0
#  set a {1 2 3 4}
#  foreach val $a {
#    set sum [expr $sum + $val]
#  }
#  return [expr $sum * sin($angle)]
#}

# Messages
#ptclmessage "Print a regular message to the simulation log." info
#ptclmessage "Print a warning message to the simulation log."
#ptclmessage "Print a progress message to the simulation log." progress

# Error
#error "Something bad happened!!!"

