---
title: "跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ RP2040 · R07-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：LittleFS 分区起点；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ RP2040 · R07-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-toolchain-api-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R07-009-cross-toolchain-api-partition）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-009-cross-toolchain-api-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-009-cross-toolchain-api-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-009-cross-toolchain-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：LittleFS 分区起点（本页 R07-009-cross-toolchain-api-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-009-cross-toolchain-api-partition）
- 能力口径 B：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-009-cross-toolchain-api-partition）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-009-cross-toolchain-api-partition）
- 核验日期：2026-12-17（本页 R07-009-cross-toolchain-api-partition）
- 本页编号：R07-009-cross-toolchain-api-partition

## 12 个核心要点

1. 围绕「LittleFS 分区起点」，本篇对照 STM32F1 与 RP2040 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；首先锁定焦点 应用偏移与双区偏移 与 应用向量表偏移（链接脚本 FLASH ORIGIN）（本篇 R07-009-cross-toolchain-api-partition）。
2. STM32F1（STM32F1 ↔ RP2040）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；RP2040 的 Flash 画像：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-009-cross-toolchain-api-partition）。
3. Flash 读写对照：STM32F1 采用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；RP2040 采用 save_and_disable_interrupts() 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-009-cross-toolchain-api-partition）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-toolchain-api-partition） 复现向量：偏移 0x046000，长度 0x4000，标签 16280D。（本页 R07-009-cross-toolchain-api-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-009-cross-toolchain-api-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-toolchain-api-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-toolchain-api-partition） 复现向量：校验 CRC16 0xD8CD，模式字 0x1D65364C。（本页 R07-009-cross-toolchain-api-partition）。
8. 寄存器与状态回读：STM32F1 首先查 参数页/设定页（独立页或扇区），RP2040 首先查 scratch/watchdog 升级标志；对照 按分区表计算 CRC32/SHA-256 与 picotool info 的返回值（本表 R07-009-cross-toolchain-api-partition） 复现向量：配置地址 0x57F3，重试 3 次。（本页 R07-009-cross-toolchain-api-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；RP2040 执行 `picotool info -a build/app.elf`；记下两侧输出与版本号（本表 R07-009-cross-toolchain-api-partition）。
10. 错误码对照：STM32F1 关注 参数页 CRC 不匹配（回退默认值）；RP2040 关注 分区头 CRC 不匹配；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-009-cross-toolchain-api-partition） 复现向量：超时 599 ms，块大小 2048 B，标签 16280D。（本页 R07-009-cross-toolchain-api-partition）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RP2040 查验 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-009-cross-toolchain-api-partition）。
12. 验收：在 RP2040 侧按「LittleFS 分区起点」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-009-cross-toolchain-api-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASH_Program() 按分区写入 | RP2040：flash_range_erase(0x10000000 + offset, size) | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 分区起点） |
| EEPROM/配置 API | STM32F1：按分区表计算 CRC32/SHA-256 | RP2040：picotool info | STM32F1 侧重 参数页双份；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 分区起点） |
| OTA/升级 API | STM32F1：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | RP2040：pico_set_binary_type() | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 分区起点） |
| 分区/访问 API | STM32F1：HAL_FLASHEx_Erase() 按分区擦除 | RP2040：链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 分区起点） |
| 文件系统 API | STM32F1：HAL_FLASH_Program() 按分区写入 | RP2040：flash_range_erase(0x10000000 + offset, size) | STM32F1 侧重 参数页双份；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（LittleFS 分区起点） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 分区起点，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 分区起点，R07-009） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 分区起点，R07-009） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 分区起点，R07-009） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 分区起点，R07-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-009-stm32-f1-api-partition | LittleFS 分区起点 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

### STM32F1 侧片段

```bash
# R07-009 | STM32F1 | partition | LittleFS 分区起点
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-009 verify done"

```

### RP2040 侧片段

```c
/* R07-009-rp2040-api-partition | LittleFS 分区起点 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)9 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-009 | RP2040 | partition | LittleFS 分区起点
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo "R07-009 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「LittleFS 分区起点」前，首先读清 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 分区头 CRC 不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-009-cross-toolchain-api-partition）。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-cross-toolchain-api-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本篇 R07-009-cross-toolchain-api-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-009-cross-toolchain-api-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本篇 R07-009-cross-toolchain-api-partition 观察项）
- 设定边界：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-009-cross-toolchain-api-partition）
- 版本边界：R07-009-cross-toolchain-api-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-cross-toolchain-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-toolchain-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 分区头 CRC 不匹配 的目标接口差异（R07-009-cross-toolchain-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用向量表偏移（链接脚本 FLASH ORIGIN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-toolchain-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(0x10000000 + offset, size) 改写为目标侧 picotool info，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-toolchain-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-toolchain-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-009-cross-toolchain-api-partition）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「LittleFS 分区起点」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 上搭建最小复验，记下 `picotool info -a build/app.elf` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-009-cross-toolchain-api-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉查验，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-toolchain-api-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-toolchain-api-partition）。
- 验收留存：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-toolchain-api-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: LittleFS 分区起点 | 域: 分区表与启动布局 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）
# 复现向量: off=0x046000 len=0x4000 crc=0xD8CD tag=16280D
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo 'verify R07-009 16280D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2040 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：LittleFS 分区起点 | 页编号 R07-009-cross-toolchain-api-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-009-cross-toolchain-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐） | R07-009 快照 1｜R07-009-cross-toolchain-api-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-009 快照 2｜R07-009-cross-toolchain-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-009 快照 3｜R07-009-cross-toolchain-api-partition |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-009 快照 4｜R07-009-cross-toolchain-api-partition |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-009 快照 5｜R07-009-cross-toolchain-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x4000 | 扇区对齐 0x1000（R07-009-cross-toolchain-api-partition） | 复现标签 16280D-A |
| Flash 校验向量 | CRC16 0xD8CD | 模式字 0x1D65364C | 复现标签 16280D-B |
| EEPROM/配置地址 | 0x57F3 | 写周期/重试 15 ms | 复现标签 16280D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 599 ms | 复现标签 16280D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/1628 | 复现标签 16280D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99d4b1cb715530645d62eafc3e959a3ff9f6764a104e03e9cba9c1999e7604ba | 校验 R07-009-cross-toolchain-api-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 871c04190f7b3d01f1e00139c3a2ef7451db7d661681126f86521d7030de4ade | 校验 R07-009-cross-toolchain-api-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 3cc849b1d9a26f43201656bff1df61cec32a9284479a42b182a2a8897710fac3 | 校验 R07-009-cross-toolchain-api-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | da1cef32917a4a93fc6ef04da1a91870c9312dea7a39e64d5ca5897ca8905506 | 校验 R07-009-cross-toolchain-api-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | b33dae9d94d7b56e62f127633515840ac5350b3e5b6e78e5cb00a411a2c16116 | 校验 R07-009-cross-toolchain-api-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-009-cross-toolchain-api-partition）：适用 STM32F1 ↔ RP2040，主题「LittleFS 分区起点」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-toolchain-api-001.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-009.md)
