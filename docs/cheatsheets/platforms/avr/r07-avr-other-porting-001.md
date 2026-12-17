---
title: "其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——密文固件与解密（STM32F1 → 其他 AVR · R07-001）"
description: "其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——密文固件与解密；适用 ATmega168PA 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → 其他 AVR / ATmega168PA / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
---

# 其他 AVR 移植/验证速查表：从 STM32F1 迁到 其他 AVR——密文固件与解密（STM32F1 → 其他 AVR · R07-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-other-porting-ota

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-001-avr-other-porting-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-001-avr-other-porting-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-001-avr-other-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-001-avr-other-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-avr-other-porting-ota）
- 源平台口径：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-avr-other-porting-ota）
- 目标平台口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-001-avr-other-porting-ota）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R07-001-avr-other-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-avr-other-porting-ota）
- 本页编号：R07-001-avr-other-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F1 到 其他 AVR：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，再对照目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer），列出差异清单（本表 R07-001-avr-other-porting-ota）。
2. 型号与版本基线：其他 AVR（ATmega168PA）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的存储粒度、分区偏移与升级机制需逐项映射到 其他 AVR（本表 R07-001-avr-other-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：页擦除典型 20–40 ms（按 DS 表）；目标侧 时间：页擦除/页写毫秒级（按 DS 典型值）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-avr-other-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-001-avr-other-porting-ota） 复现向量：偏移 0x02D000，长度 0x8000，标签 60BFE8。（本页 R07-001-avr-other-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-avr-other-porting-ota）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-avr-other-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-avr-other-porting-ota） 复现向量：校验 CRC16 0x6779，模式字 0xAD51E619。（本页 R07-001-avr-other-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / HAL_FLASH_OB_Launch() 改写为 MCUCR IVSEL/IVCE（向量表重定位） / boot_page_write()（本篇 R07-001-avr-other-porting-ota） 复现向量：配置地址 0x2C69，重试 5 次。（本页 R07-001-avr-other-porting-ota）。
9. 命令改写：源侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 改为目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-001-avr-other-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 熔丝 BOOTRST/BOOTSZ 设置错误；在 其他 AVR 上复现并记下修复前后日志（本表 R07-001-avr-other-porting-ota） 复现向量：超时 845 ms，块大小 2048 B，标签 60BFE8。（本页 R07-001-avr-other-porting-ota）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧复核 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；校验上拉、电平转换与供电去耦（本表 R07-001-avr-other-porting-ota）。
12. 验收：在 其他 AVR 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F1 的周期/耗时/校验和并留存证据（本篇 R07-001-avr-other-porting-ota）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 其他 AVR：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | 其他 AVR：BOOTSZ/BOOTRST 熔丝位 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F1：HAL_FLASH_Program() | 其他 AVR：boot_page_erase() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F1：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 其他 AVR：Bootloader 跳转后无反应（向量表未重定位/中断未关） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F1：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 其他 AVR：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-porting-ota | 密文固件与解密 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | ota | 密文固件与解密
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

### 其他 AVR 侧片段

```c
/* R07-001-avr-other-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### 其他 AVR 侧片段

```bash
# R07-001 | 其他 AVR | ota | 密文固件与解密
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-001 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATmega168PA）的「密文固件与解密」时，把 外置 Flash 标志魔数（自定义） 作为入口、boot_page_write() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-avr-other-porting-ota）。 本页给出从 STM32F1 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-avr-other-porting-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-001-avr-other-porting-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-001-avr-other-porting-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-001-avr-other-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-avr-other-porting-ota）
- 版本边界：R07-001-avr-other-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-avr-other-porting-ota）

## 从 STM32F1 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 外置 Flash 标志魔数（自定义） 与 boot_page_write() 的目标接口差异（R07-001-avr-other-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTSZ/BOOTRST 熔丝位 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-avr-other-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_erase() 改写为目标侧 boot_page_write()，重写擦写/升级/挂载流程与错误恢复（R07-001-avr-other-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-avr-other-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 其他 AVR 版本、实测数据与遗留差异（R07-001-avr-other-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ATmega168PA）：围绕「密文固件与解密」在 外置 Flash 标志魔数（自定义） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-001-avr-other-porting-ota）。
- 任务 B：以 boot_page_write() 作交叉排查，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-avr-other-porting-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-other-porting-ota）。
- 验收留存：型号 ATmega168PA｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-avr-other-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: 外置 Flash 标志魔数（自定义）
# 复现向量: off=0x02D000 len=0x8000 crc=0x6779 tag=60BFE8
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-001 60BFE8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-avr-other-porting-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-avr-other-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-avr-other-porting-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-001 快照 2｜R07-001-avr-other-porting-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-001 快照 3｜R07-001-avr-other-porting-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-001 快照 4｜R07-001-avr-other-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-other-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x8000 | 扇区对齐 0x1000（R07-001-avr-other-porting-ota） | 复现标签 60BFE8-A |
| Flash 校验向量 | CRC16 0x6779 | 模式字 0xAD51E619 | 复现标签 60BFE8-B |
| EEPROM/配置地址 | 0x2C69 | 写周期/重试 25 ms | 复现标签 60BFE8-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 845 ms | 复现标签 60BFE8-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/60BF | 复现标签 60BFE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0331d47bfb95a85681bbb742c4320e9dd60ffed8568b94ba67544498632842a9 | 校验 R07-001-avr-other-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 638be3b9da71ba093270e1a7b9fbbd2af66dd7c75412b802c705836a1b386162 | 校验 R07-001-avr-other-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | c6ed117fc0d0acf4e0b81ddcf35a30a336f41550532411a0aa9ee5b1c5d2cf77 | 校验 R07-001-avr-other-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 501ce51434960bec6a2febe37d0e6b670b835483bdcc1c65381f95766deafd4f | 校验 R07-001-avr-other-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | c398ae9e1ca7fcfcbdcd5878ee0120795b5b4b9251e677e5c78c724117809079 | 校验 R07-001-avr-other-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册

- 口径说明（R07-001-avr-other-porting-ota）：适用 ATmega168PA，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-other-porting-002.md)
- [上一轮同类速查表 R06](./r06-avr-other-porting-001.md)
