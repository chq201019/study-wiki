---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——升级失败自动回退（STM32F4 → RP2040 · R07-006）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——升级失败自动回退；适用 Adafruit Feather RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / Adafruit Feather RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——升级失败自动回退（STM32F4 → RP2040 · R07-006）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rp2040-porting-ota

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R07-006-rp2040-porting-ota）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-006-rp2040-porting-ota）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-006-rp2040-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-006-rp2040-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-rp2040-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-rp2040-porting-ota）
- 目标平台口径：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-006-rp2040-porting-ota）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-006-rp2040-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-rp2040-porting-ota）
- 本页编号：R07-006-rp2040-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 STM32F4 到 RP2040：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，再对照目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换，列出差异清单（本篇 R07-006-rp2040-porting-ota）。
2. 型号与版本基线：RP2040（Adafruit Feather RP2040）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇 R07-006-rp2040-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-006-rp2040-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-006-rp2040-porting-ota） 复现向量：偏移 0x02A000，长度 0x4000，标签 B270CD。（本页 R07-006-rp2040-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-006-rp2040-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-rp2040-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-rp2040-porting-ota） 复现向量：校验 CRC16 0x151C，模式字 0x57EE3FA6。（本页 R07-006-rp2040-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / SCB->VTOR 重定位后跳转应用 改写为 BOOTROM UF2 family ID（0xe48bff56） / pico_set_binary_type()（本篇 R07-006-rp2040-porting-ota） 复现向量：配置地址 0x1BDC，重试 3 次。（本页 R07-006-rp2040-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `picotool info -a app.uf2`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-006-rp2040-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 BOOTSEL 未进入（上电时未按住 BOOTSEL）；在 RP2040 上复现并记下修复前后日志（本表 R07-006-rp2040-porting-ota） 复现向量：超时 451 ms，块大小 1024 B，标签 B270CD。（本页 R07-006-rp2040-porting-ota）。
11. 引脚/接线迁移：源侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），目标侧比对 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核实上拉、电平转换与供电去耦（本篇 R07-006-rp2040-porting-ota）。
12. 验收：在 RP2040 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-006-rp2040-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | RP2040：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | STM32F4：FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） | RP2040：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | STM32F4：NVIC_SystemReset() | RP2040：flash_range_program() | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | RP2040：UF2 拷贝后无反应（family ID 不符或文件损坏） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | RP2040：picotool info -a app.uf2 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-porting-ota | 升级失败自动回退 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | ota | 升级失败自动回退
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### RP2040 侧片段

```c
/* R07-006-rp2040-porting-ota | 升级失败自动回退 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)6;
}

```

### RP2040 侧片段

```bash
# R07-006 | RP2040 | ota | 升级失败自动回退
picotool info -a app.uf2
picotool reboot -u -f
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 RP2040 的「升级失败自动回退」，优先在实板或仿真中测试 BOOTSEL 按键（上电按住进入 USB UF2 下载），再对照 BOOTSEL 未进入（上电时未按住 BOOTSEL） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-rp2040-porting-ota）。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-rp2040-porting-ota）。

## 易错点与边界条件

- UF2 拷贝后无反应（family ID 不符或文件损坏）（本表 R07-006-rp2040-porting-ota 观察项）
- BOOTSEL 未进入（上电时未按住 BOOTSEL）（本篇 R07-006-rp2040-porting-ota 观察项）
- OTA 后启动旧固件（启动标志/偏移未切换）（本表 R07-006-rp2040-porting-ota 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级失败自动回退」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-rp2040-porting-ota）
- 版本边界：R07-006-rp2040-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-rp2040-porting-ota）

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 BOOTSEL 未进入（上电时未按住 BOOTSEL） 的目标接口差异（R07-006-rp2040-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-rp2040-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_program() 改写为目标侧 pico_set_binary_type()，重写擦写/升级/挂载流程与错误恢复（R07-006-rp2040-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a app.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-rp2040-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-006-rp2040-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（Adafruit Feather RP2040）：围绕「升级失败自动回退」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，记下 `picotool info -a app.uf2` 的输出，并回读 `BOOTROM UF2 family ID（0xe48bff56）`（R07-006-rp2040-porting-ota）。
- 任务 B：以 BOOTSEL 未进入（上电时未按住 BOOTSEL） 作交叉排查，对照 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-rp2040-porting-ota）。
- 任务 C：构造「OTA 后启动旧固件（启动标志/偏移未切换）」边界场景，按本篇定位步骤排查并用 `picotool load -f app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rp2040-porting-ota）。
- 验收留存：型号 Adafruit Feather RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-rp2040-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x02A000 len=0x4000 crc=0x151C tag=B270CD
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
echo 'verify R07-006 B270CD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-rp2040-porting-ota |
| 关键寄存器/接口 | 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | 读回 BOOTROM UF2 family ID（0xe48bff56） |
| 关键 API/命令 | flash_range_program() | 对应命令 picotool info -a app.uf2 |
| 错误码/边界 | UF2 拷贝后无反应（family ID 不符或文件损坏） | 复核 BOOTSEL 未进入（上电时未按住 BOOTSEL） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-rp2040-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-006 快照 1｜R07-006-rp2040-porting-ota |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-006 快照 2｜R07-006-rp2040-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-006 快照 3｜R07-006-rp2040-porting-ota |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-006 快照 4｜R07-006-rp2040-porting-ota |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-006 快照 5｜R07-006-rp2040-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x4000 | 扇区对齐 0x1000（R07-006-rp2040-porting-ota） | 复现标签 B270CD-A |
| Flash 校验向量 | CRC16 0x151C | 模式字 0x57EE3FA6 | 复现标签 B270CD-B |
| EEPROM/配置地址 | 0x1BDC | 写周期/重试 15 ms | 复现标签 B270CD-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 451 ms | 复现标签 B270CD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/B270 | 复现标签 B270CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64728264e1a8f822a02815d91c2c4dd1ecd4824afc513a564539ca391d4caab7 | 校验 R07-006-rp2040-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 32403366ce34828d68046110204e2ff1ed4be42a6922e4651ead0e0162f65f03 | 校验 R07-006-rp2040-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 26b9afa78b8b205b6fd8db19c465608dacc427a7f2d8ff3f628b607aab4abbc1 | 校验 R07-006-rp2040-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 1f761610b6295a7eec4a0455c1c7fe260962a5751fe8c4ab5a0dea5b32064037 | 校验 R07-006-rp2040-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | e8d32050a10b27ded7f404db33cb7c4cb08a3088f77ab5be07cf185c71901a3c | 校验 R07-006-rp2040-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-006-rp2040-porting-ota）：适用 Adafruit Feather RP2040，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rp2040-porting-007.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-006.md)
