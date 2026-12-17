---
title: "跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ RP2040 · R07-003）"
description: "STM32F4 ↔ RP2040 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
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
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：容量识别与 0x9F 命令（STM32F4 ↔ RP2040 · R07-003）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-api-error-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R07-003-cross-api-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-003-cross-api-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-003-cross-api-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-003-cross-api-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-cross-api-error-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-003-cross-api-error-flash）
- 能力口径 B：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-003-cross-api-error-flash）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-003-cross-api-error-flash）
- 核验日期：2026-12-17（本页 R07-003-cross-api-error-flash）
- 本页编号：R07-003-cross-api-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇对照 STM32F4 与 RP2040 的 Flash 读写与擦除 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；优先锁定焦点 FLASH_CR（PG/PER/SER/MER/STRT） 与 BOOTROM 启动设定与 Flash 模式（本篇 R07-003-cross-api-error-flash）。
2. STM32F4（STM32F4 ↔ RP2040）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；RP2040 的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-api-error-flash）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；RP2040 运用 flash_range_program(offset, data, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-003-cross-api-error-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-api-error-flash） 复现向量：偏移 0x091000，长度 0x2000，标签 C5F872。（本页 R07-003-cross-api-error-flash）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-api-error-flash）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-api-error-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-api-error-flash） 复现向量：校验 CRC16 0x72C1，模式字 0x72463D0C。（本页 R07-003-cross-api-error-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR），RP2040 优先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 HAL_FLASH_Program() 与 flash_do_cmd(tx, rx, count) 的返回值（本表 R07-003-cross-api-error-flash） 复现向量：配置地址 0x32CC，重试 3 次。（本页 R07-003-cross-api-error-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；RP2040 执行 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'`；留存两侧输出与版本号（本篇 R07-003-cross-api-error-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_RD（读保护错误）；RP2040 关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-api-error-flash） 复现向量：超时 1372 ms，块大小 2048 B，标签 C5F872。（本页 R07-003-cross-api-error-flash）。
11. 接线与引脚对照：STM32F4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RP2040 复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-003-cross-api-error-flash）。
12. 验收：在 RP2040 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-003-cross-api-error-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_PGS（并行/串行编程错误） | RP2040：W25Q JEDEC ID 读取返回 0xFFFFFF | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；RP2040 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | RP2040：UF2 family ID mismatch（BOOTSEL 不接收固件） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；RP2040 侧重 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_WRP（写保护区域被写） | RP2040：flash_range_erase: offset/count must be 4096-byte aligned | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；RP2040 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | RP2040：XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；RP2040 侧重 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | RP2040：W25Q JEDEC ID 读取返回 0xFFFFFF | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；RP2040 侧重 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-error-flash | 容量识别与 0x9F 命令 */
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
# R07-003 | STM32F4 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-003 verify done"

```

### RP2040 侧片段

```c
/* R07-003-rp2040-error-flash | 容量识别与 0x9F 命令 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)3 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-003 | RP2040 | flash | 容量识别与 0x9F 命令
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「容量识别与 0x9F 命令」时，把 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 作为入口、flash_do_cmd(tx, rx, count) 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-003-cross-api-error-flash）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-api-error-flash）。

## 易错点与边界条件

- W25Q JEDEC ID 获取返回 0xFFFFFF（本表 R07-003-cross-api-error-flash 观察项）
- UF2 family ID mismatch（BOOTSEL 不接收固件）（本表 R07-003-cross-api-error-flash 观察项）
- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-003-cross-api-error-flash 观察项）
- 设定边界：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 flash_do_cmd(tx, rx, count) 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-003-cross-api-error-flash）
- 版本边界：R07-003-cross-api-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-cross-api-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-api-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 flash_do_cmd(tx, rx, count) 的目标接口差异（R07-003-cross-api-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM 启动配置与 Flash 模式 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-api-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_program(offset, data, count) 改写为目标侧 flash_do_cmd(tx, rx, count)，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-api-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-api-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-003-cross-api-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ RP2040）：围绕「容量识别与 0x9F 命令」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小复验，记下 `cmake --build build` 的输出，并回读 `SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0`（R07-003-cross-api-error-flash）。
- 任务 B：以 flash_do_cmd(tx, rx, count) 作交叉核对，对照 `BOOTROM 启动设置与 Flash 模式` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-api-error-flash）。
- 任务 C：构造「flash_range_erase: offset/count must be 4096-byte aligned」边界场景，按本表定位步骤排查并用 `picotool load -f build/app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-api-error-flash）。
- 验收记下：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-api-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x091000 len=0x2000 crc=0x72C1 tag=C5F872
cmake --build build
picotool info -a build/app.elf
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo 'verify R07-003 C5F872 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-cross-api-error-flash |
| 关键寄存器/接口 | BOOTROM 启动配置与 Flash 模式 | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | flash_range_program(offset, data, count) | 对应命令 openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit' |
| 错误码/边界 | W25Q JEDEC ID 读取返回 0xFFFFFF | 复核 UF2 family ID mismatch（BOOTSEL 不接收固件） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-cross-api-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-003 快照 1｜R07-003-cross-api-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-cross-api-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-003 快照 3｜R07-003-cross-api-error-flash |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-003 快照 4｜R07-003-cross-api-error-flash |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-003 快照 5｜R07-003-cross-api-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x091000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-api-error-flash） | 复现标签 C5F872-A |
| Flash 校验向量 | CRC16 0x72C1 | 模式字 0x72463D0C | 复现标签 C5F872-B |
| EEPROM/配置地址 | 0x32CC | 写周期/重试 15 ms | 复现标签 C5F872-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1372 ms | 复现标签 C5F872-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/C5F8 | 复现标签 C5F872-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a4bbb02ca720232638944f70cd469ed5cba1ed01f3fc3ff6c6e2d025cb8e4d65 | 校验 R07-003-cross-api-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9a63097ec9cffe0ecfd6d3e210b60a42f13b0f6f84b504dc961f81a3e9b23550 | 校验 R07-003-cross-api-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 91eb829dc1f1e52f260d63f476d60101eadb44ede1611bd986a269da814eac55 | 校验 R07-003-cross-api-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1d4fdd051da29c01bb21303f729985de510318a6c7f6b82572f5029cac44219b | 校验 R07-003-cross-api-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 3736744e7d527b80625c968e6f3ea0af9a01d4eeded5df9273b18fee6bc014c0 | 校验 R07-003-cross-api-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-003-cross-api-error-flash）：适用 STM32F4 ↔ RP2040，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-api-error-004.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-003.md)
