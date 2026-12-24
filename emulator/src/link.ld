ENTRY(entry)
SECTIONS {
  . = 0x00010000;
  .text : { KEEP(*(.entry)) *(.text*) *(.rodata*) }
  /DISCARD/ : { *(.comment*) *(.note*) *(.ARM.exidx*) *(.ARM.extab*) *(.eh_frame*) }
}
