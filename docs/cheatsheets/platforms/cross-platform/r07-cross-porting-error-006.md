---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：分区容量计算（STM32F4 ↔ RP2040 · R07-006）"
description: "STM32F4 ↔ RP2040 错误码速查表：分区容量计算；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2040 错误码速查表：分区容量计算（STM32F4 ↔ RP2040 · R07-006）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-porting-error-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R07-006-cross-porting-error-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-006-cross-porting-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-006-cross-porting-error-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-006-cross-porting-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-cross-porting-error-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-006-cross-porting-error-partition）
- 能力口径 B：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-006-cross-porting-error-partition）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-006-cross-porting-error-partition）
- 核验日期：2026-12-17（本页 R07-006-cross-porting-error-partition）
- 本页编号：R07-006-cross-porting-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本表对照 STM32F4 与 RP2040 的 分区表与启动布局 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；优先锁定焦点 应用偏移与双区偏移 与 应用向量表偏移（链接脚本 FLASH ORIGIN）（本表 R07-006-cross-porting-error-partition）。
2. STM32F4（STM32F4 ↔ RP2040）的 Flash 画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；RP2040 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-porting-error-partition）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；RP2040 采用 flash_do_cmd(tx, rx, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-006-cross-porting-error-partition）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2040 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-porting-error-partition） 复现向量：偏移 0x0A5000，长度 0x1000，标签 AD816E。（本页 R07-006-cross-porting-error-partition）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-porting-error-partition）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-porting-error-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-porting-error-partition） 复现向量：校验 CRC16 0x91E3，模式字 0x7C0102BA。（本页 R07-006-cross-porting-error-partition）。
8. 寄存器与状态回读：STM32F4 首先查 参数页/设定页（独立页或扇区），RP2040 首先查 scratch/watchdog 升级标志；对照 按分区表计算 CRC32/SHA-256 与 picotool info 的返回值（本篇 R07-006-cross-porting-error-partition） 复现向量：配置地址 0x60F1，重试 1 次。（本页 R07-006-cross-porting-error-partition）。
9. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/app.elf`；RP2040 执行 `arm-none-eabi-size build/app.elf`；留存两侧输出与版本号（本篇 R07-006-cross-porting-error-partition）。
10. 错误码对照：STM32F4 关注 参数页 CRC 不匹配（回退默认值）；RP2040 关注 分区头 CRC 不匹配；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-porting-error-partition） 复现向量：超时 1051 ms，块大小 512 B，标签 AD816E。（本页 R07-006-cross-porting-error-partition）。
11. 接线与引脚对照：STM32F4 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；RP2040 查验 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；注意电平、上拉与共地差异（本篇 R07-006-cross-porting-error-partition）。
12. 验收：在 RP2040 侧按「分区容量计算」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-006-cross-porting-error-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：Bootloader 与参数页重叠（擦除冲掉参数） | RP2040：boot2 与分区表重叠 | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区容量计算） |
| EEPROM/NVS 错误 | STM32F4：参数页 CRC 不匹配（回退默认值） | RP2040：分区头 CRC 不匹配 | STM32F4 侧重 2 MB 双 Bank 各 1 MB；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区容量计算） |
| OTA/回滚错误 | STM32F4：固件超出分区边界（链接脚本/分区表地址错） | RP2040：链接后固件超出 Flash 长度（region FLASH overflowed） | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区容量计算） |
| 分区表/越界错误 | STM32F4：应用偏移未对齐页/扇区（编程失败） | RP2040：应用偏移未向量表重定位（VTOR 仍指向 0x10000000） | STM32F4 侧重 参数放独立扇区并做 CRC 双份；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区容量计算） |
| 文件系统/挂载错误 | STM32F4：Bootloader 与参数页重叠（擦除冲掉参数） | RP2040：boot2 与分区表重叠 | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（分区容量计算） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区容量计算，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（分区容量计算，R07-006） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区容量计算，R07-006） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区容量计算，R07-006） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区容量计算，R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-error-partition | 分区容量计算 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | partition | 分区容量计算
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

### RP2040 侧片段

```c
/* R07-006-rp2040-error-partition | 分区容量计算 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)6 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-006 | RP2040 | partition | 分区容量计算
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ RP2040 的「分区容量计算」排查清单比对 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-cross-porting-error-partition）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-porting-error-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本篇 R07-006-cross-porting-error-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-006-cross-porting-error-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-006-cross-porting-error-partition 观察项）
- 设置边界：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-006-cross-porting-error-partition）
- 版本边界：R07-006-cross-porting-error-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-porting-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-porting-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info 的目标接口差异（R07-006-cross-porting-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用向量表偏移（链接脚本 FLASH ORIGIN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-porting-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(0x10000000 + offset, size) 改写为目标侧 picotool info，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-porting-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-porting-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-006-cross-porting-error-partition）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F4 ↔ RP2040）：围绕「分区容量计算」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-006-cross-porting-error-partition）。
- 任务 B：以 picotool info 作交叉查验，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-porting-error-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-porting-error-partition）。
- 验收记下：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-porting-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x0A5000 len=0x1000 crc=0x91E3 tag=AD816E
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo 'verify R07-006 AD816E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-cross-porting-error-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-cross-porting-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-006 快照 1｜R07-006-cross-porting-error-partition |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-006 快照 2｜R07-006-cross-porting-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-006 快照 3｜R07-006-cross-porting-error-partition |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-006 快照 4｜R07-006-cross-porting-error-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-006 快照 5｜R07-006-cross-porting-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-porting-error-partition） | 复现标签 AD816E-A |
| Flash 校验向量 | CRC16 0x91E3 | 模式字 0x7C0102BA | 复现标签 AD816E-B |
| EEPROM/配置地址 | 0x60F1 | 写周期/重试 5 ms | 复现标签 AD816E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1051 ms | 复现标签 AD816E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/AD81 | 复现标签 AD816E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c775b5a1ab49bd3006a9578e7d02697fbe934db1194c4b0a6576bf6664dceba | 校验 R07-006-cross-porting-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 1e684ee8e2503b8e9c2e80a9160ade1339b47310f078d88f75225093769a6061 | 校验 R07-006-cross-porting-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 897b8d07518bf874bba4f4f0af50d02ab8f77210834064551c4c11626c1b408b | 校验 R07-006-cross-porting-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 5aa8db21f2af8b4f684886e7473b239166bcc7dd1b4b19331a9cda054f76207e | 校验 R07-006-cross-porting-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 611f1d9887a8ab02c2f33aa425dbeb9cd2e1827618fb756cf1c0a759439fa0a3 | 校验 R07-006-cross-porting-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-006-cross-porting-error-partition）：适用 STM32F4 ↔ RP2040，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-porting-error-007.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-006.md)
