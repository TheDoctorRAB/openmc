########################################################################
#
# @TheDoctorRAB
#
########################################################################
#
# OpenMC
#
########################################################################
#
# Jezebel
# Bare Pu Sphere
#
########################################################################
#
# Model notes
#
# Origin - 000 sphere center
#
########################################################################
#
# imports
#
import openmc
import numpy
import matplotlib
import matplotlib.pyplot as plot
from matplotlib.ticker import MultipleLocator
#
# command line
#
from sys import argv
script=argv
#
###
#
# screen resolution
#
import tkinter
root=tkinter.Tk()
#
########################################################################
#
# SCREEN RESOLUTION
#
###
#
# pixels
#
width=root.winfo_screenwidth()
height=root.winfo_screenheight()
#
###
#
# mm
#
width_mm=root.winfo_screenmmwidth()
height_mm=root.winfo_screenmmheight()
#
###
#
# in
#
width_in=width_mm/25.4
height_in=height_mm/25.4
#
###
#
# dpi
#
width_dpi=width/width_in
height_dpi=height/height_in
#
dpi_values=(96,120,144,168,192)
current_dpi=width_dpi
minimum=1000
#
for dval in dpi_values:
  difference=abs(dval-width_dpi)
  if difference<minimum:
    minimum=difference
    current_dpi=dval
#
###
#
# output to screen
#
print('width: %i px, height: %i px'%(width,height))
print('width: %i mm, height: %i mm'%(width_mm,height_mm))
print('width: %0.f in, height: %0.f in'%(width_in,height_in))
print('width: %0.f dpi, height: %0.f dpi'%(width_dpi,height_dpi))
print('size is %0.f %0.f'%(width,height))
print('current DPI is %0.f' % (current_dpi))
#
########################################################################
#
# MATERIALS
#
plutonium=openmc.Material(name='Plutonium Sphere')
plutonium.add_nuclide('Pu239',1.0,percent_type='wo')
plutonium.set_density('g/cm3',19.84)
#
materials=openmc.Materials([plutonium])
#
########################################################################
#
# GEOMETRY
#
sphere_surface=openmc.Sphere(x0=0.0,y0=0.0,z0=0.0,r=5.5,boundary_type='vacuum')
sphere_cell=openmc.Cell(name='Jezebel',fill=plutonium,region=-sphere_surface)
#
geometry=openmc.Geometry([sphere_cell])
#
########################################################################
#
# SETTINGS
#
### kcode
#
settings=openmc.Settings()
settings.run_mode='eigenvalue'
settings.particles=10000
settings.inactive=100
settings.batches=550
#
### ksrc
#
radius=5.5
spatial_distribution=openmc.stats.spherical_uniform(r_outer=radius,origin=(0.0,0.0,0.0))
settings.source=openmc.IndependentSource(space=spatial_distribution,constraints={'fissionable':True})
#
########################################################################
#
# EXPORT
#
materials.export_to_xml()
geometry.export_to_xml()
settings.export_to_xml()
#
########################################################################
#
# RUN
#
openmc.run(output=True)
#
########################################################################
