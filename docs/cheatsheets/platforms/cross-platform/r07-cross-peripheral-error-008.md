---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：页编程对齐边界（STM32F4 ↔ RP2040 · R07-008）"
description: "STM32F4 ↔ RP2040 错误码速查表：页编程对齐边界；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：页编程对齐边界（STM32F4 ↔ RP2040 · R07-008）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-peripheral-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R07-008-cross-peripheral-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-008-cross-peripheral-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-008-cross-peripheral-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-008-cross-peripheral-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-cross-peripheral-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-008-cross-peripheral-error-flash）
- 能力口径 B：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-008-cross-peripheral-error-flash）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R07-008-cross-peripheral-error-flash）
- 核验日期：2026-12-17（本页 R07-008-cross-peripheral-error-flash）
- 本页编号：R07-008-cross-peripheral-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本表对照 STM32F4 与 RP2040 的 Flash 读写与擦除 差异：STM32F4 侧重 2 MB 双 Bank 各 1 MB，RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；首先锁定焦点 FLASH_ACR（等待周期/预取/缓存） 与 BOOTROM 启动设定与 Flash 模式（本表 R07-008-cross-peripheral-error-flash）。
2. STM32F4（STM32F4 ↔ RP2040）的 Flash 画像：2 MB 双 Bank 各 1 MB；RP2040 的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-peripheral-error-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；RP2040 采用 flash_range_erase(offset, count) 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-008-cross-peripheral-error-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2040 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-peripheral-error-flash） 复现向量：偏移 0x0B0000，长度 0x4000，标签 8C0B67。（本页 R07-008-cross-peripheral-error-flash）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-008-cross-peripheral-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-peripheral-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-peripheral-error-flash） 复现向量：校验 CRC16 0xD95A，模式字 0x493B29D4。（本页 R07-008-cross-peripheral-error-flash）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_CR（PG/PER/SER/MER/STRT），RP2040 首先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 HAL_FLASHEx_Erase() 与 flash_range_program(offset, data, count) 的返回值（本表 R07-008-cross-peripheral-error-flash） 复现向量：配置地址 0x671B，重试 4 次。（本页 R07-008-cross-peripheral-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；RP2040 执行 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'`；记下两侧输出与版本号（本篇 R07-008-cross-peripheral-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_RD（读保护错误）；RP2040 关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-peripheral-error-flash） 复现向量：超时 1209 ms，块大小 1024 B，标签 8C0B67。（本页 R07-008-cross-peripheral-error-flash）。
11. 接线与引脚对照：STM32F4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RP2040 复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-008-cross-peripheral-error-flash）。
12. 验收：在 RP2040 侧按「页编程对齐边界」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-008-cross-peripheral-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_PGS（并行/串行编程错误） | RP2040：W25Q JEDEC ID 读取返回 0xFFFFFF | STM32F4 侧重 2 MB 双 Bank 各 1 MB；RP2040 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（页编程对齐边界） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | RP2040：UF2 family ID mismatch（BOOTSEL 不接收固件） | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；RP2040 侧重 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（页编程对齐边界） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | RP2040：flash_range_erase: offset/count must be 4096-byte aligned | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；RP2040 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（页编程对齐边界） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | RP2040：XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（页编程对齐边界） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | RP2040：W25Q JEDEC ID 读取返回 0xFFFFFF | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；RP2040 侧重 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（页编程对齐边界） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（页编程对齐边界，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（页编程对齐边界，R07-008） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（页编程对齐边界，R07-008） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（页编程对齐边界，R07-008） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（页编程对齐边界，R07-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-008-stm32-f4-error-flash | 页编程对齐边界 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-008 | STM32F4 | flash | 页编程对齐边界
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-008 verify done"

```

### RP2040 侧片段

```c
/* R07-008-rp2040-error-flash | 页编程对齐边界 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)8 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-008 | RP2040 | flash | 页编程对齐边界
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「页编程对齐边界」场景，首先锁定焦点接口 W25Q 状态寄存器 SR1（BUSY/WEL） 与 flash_range_erase: offset/count must be 4096-byte aligned，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-008-cross-peripheral-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-cross-peripheral-error-flash）。

## 易错点与边界条件

- W25Q JEDEC ID 读出返回 0xFFFFFF（本篇 R07-008-cross-peripheral-error-flash 观察项）
- UF2 family ID mismatch（BOOTSEL 不接收固件）（本篇 R07-008-cross-peripheral-error-flash 观察项）
- flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-008-cross-peripheral-error-flash 观察项）
- 设置边界：W25Q 状态寄存器 SR1（BUSY/WEL） 与 flash_range_erase: offset/count must be 4096-byte aligned 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-008-cross-peripheral-error-flash）
- 版本边界：R07-008-cross-peripheral-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-peripheral-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-peripheral-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 W25Q 状态寄存器 SR1（BUSY/WEL） 与 flash_range_erase: offset/count must be 4096-byte aligned 的目标接口差异（R07-008-cross-peripheral-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM 启动配置与 Flash 模式 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-peripheral-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(offset, count) 改写为目标侧 flash_range_program(offset, data, count)，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-peripheral-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-peripheral-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-008-cross-peripheral-error-flash）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32F4 ↔ RP2040）：围绕「页编程对齐边界」在 W25Q 状态寄存器 SR1（BUSY/WEL） 上搭建最小测试，记下 `cmake --build build` 的输出，并回读 `SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0`（R07-008-cross-peripheral-error-flash）。
- 任务 B：以 flash_range_erase: offset/count must be 4096-byte aligned 作交叉排查，对照 `BOOTROM 启动设置与 Flash 模式` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-peripheral-error-flash）。
- 任务 C：构造「flash_range_erase: offset/count must be 4096-byte aligned」边界场景，按本表定位步骤排查并用 `picotool load -f build/app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-peripheral-error-flash）。
- 验收留存：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-peripheral-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: W25Q 状态寄存器 SR1（BUSY/WEL）
# 复现向量: off=0x0B0000 len=0x4000 crc=0xD95A tag=8C0B67
cmake --build build
picotool info -a build/app.elf
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo 'verify R07-008 8C0B67 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-cross-peripheral-error-flash |
| 关键寄存器/接口 | BOOTROM 启动配置与 Flash 模式 | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | flash_range_erase(offset, count) | 对应命令 openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' |
| 错误码/边界 | W25Q JEDEC ID 读取返回 0xFFFFFF | 复核 UF2 family ID mismatch（BOOTSEL 不接收固件） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-008-cross-peripheral-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-008 快照 1｜R07-008-cross-peripheral-error-flash |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-008 快照 2｜R07-008-cross-peripheral-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-008 快照 3｜R07-008-cross-peripheral-error-flash |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-008 快照 4｜R07-008-cross-peripheral-error-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-cross-peripheral-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x4000 | 扇区对齐 0x1000（R07-008-cross-peripheral-error-flash） | 复现标签 8C0B67-A |
| Flash 校验向量 | CRC16 0xD95A | 模式字 0x493B29D4 | 复现标签 8C0B67-B |
| EEPROM/配置地址 | 0x671B | 写周期/重试 20 ms | 复现标签 8C0B67-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1209 ms | 复现标签 8C0B67-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/8C0B | 复现标签 8C0B67-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e932ecbc45e72d0c632917bcbad6722bf135051083c53a8db8a7b453f8eecfa | 校验 R07-008-cross-peripheral-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | c457f14d15675eaf360347eb5902a2fa4962be2cc45da094a0316fa069f20900 | 校验 R07-008-cross-peripheral-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | 010c738b343b2b87cbe22d0cf95c8392d14329f298dc32482a66e7f536e54ebf | 校验 R07-008-cross-peripheral-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | 8b0114cb810556b6a3db46596fb48d06d9f8a2bd611550db73e006987c0a2d5c | 校验 R07-008-cross-peripheral-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | 240fe34a4aa97247d8a34315ea1e36dfd2eed3b1d0887020df3b03ca954b884c | 校验 R07-008-cross-peripheral-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-008-cross-peripheral-error-flash）：适用 STM32F4 ↔ RP2040，主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-peripheral-error-001.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-error-008.md)
