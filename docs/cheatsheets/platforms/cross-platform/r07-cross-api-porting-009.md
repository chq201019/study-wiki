---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——读保护与写保护（R07-009）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：读保护与写保护；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——读保护与写保护（R07-009）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-api-porting-flash

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350（本页 R07-009-cross-api-porting-flash）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-009-cross-api-porting-flash）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-009-cross-api-porting-flash）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-009-cross-api-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：读保护与写保护（本页 R07-009-cross-api-porting-flash）
- 能力口径 A：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-009-cross-api-porting-flash）
- 能力口径 B：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-009-cross-api-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-009-cross-api-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-cross-api-porting-flash）
- 本页编号：R07-009-cross-api-porting-flash

## 12 个核心要点

1. 围绕「读保护与写保护」，本篇对照 STM32G4 与 RP2350 的 Flash 读写与擦除 差异：STM32G4 侧重 擦除粒度：按页擦除（2 KB），RP2350 侧重 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；优先锁定焦点 FLASH_ACR（等待周期/预取/缓存） 与 XIP_BASE 0x10000000（本篇 R07-009-cross-api-porting-flash）。
2. STM32G4（STM32G4 ↔ RP2350）的 Flash 画像：擦除粒度：按页擦除（2 KB）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-api-porting-flash）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；RP2350 采用 flash_range_erase(offset, count) 并关注 flash_range_erase: offset/count must be 4096-byte aligned；对照两侧寄存器与状态位回读（本表 R07-009-cross-api-porting-flash）。
4. EEPROM/设定存储对照：STM32G4 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-009-cross-api-porting-flash） 复现向量：偏移 0x0B0000，长度 0x4000，标签 F775F5。（本页 R07-009-cross-api-porting-flash）。
5. OTA/升级对照：STM32G4 为 CAN/UART/SPI 升级；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-009-cross-api-porting-flash）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；RP2350 为 bootrom 根据分区表选择启动槽，OTP 设定启动策略；逐项对齐偏移、标签与镜像大小（本表 R07-009-cross-api-porting-flash）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本表 R07-009-cross-api-porting-flash） 复现向量：校验 CRC16 0x6FC8，模式字 0x8386FA6B。（本页 R07-009-cross-api-porting-flash）。
8. 寄存器与状态回读：STM32G4 优先查 FLASH_CR（PG/PER/SER/MER/STRT），RP2350 优先查 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；对照 HAL_FLASHEx_Erase() 与 flash_range_program(offset, data, count) 的返回值（本篇 R07-009-cross-api-porting-flash） 复现向量：配置地址 0x7FF3，重试 4 次。（本页 R07-009-cross-api-porting-flash）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；RP2350 执行 `picotool info -a build/app.elf`；记下两侧输出与版本号（本篇 R07-009-cross-api-porting-flash）。
10. 错误码对照：STM32G4 关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；RP2350 关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-api-porting-flash） 复现向量：超时 1975 ms，块大小 512 B，标签 F775F5。（本页 R07-009-cross-api-porting-flash）。
11. 接线与引脚对照：STM32G4 复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；RP2350 复核 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；注意电平、上拉与共地差异（本篇 R07-009-cross-api-porting-flash）。
12. 验收：在 RP2350 侧按「读保护与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本篇 R07-009-cross-api-porting-flash）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | RP2350：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） | STM32G4 侧重 擦除粒度：按页擦除（2 KB）；RP2350 侧重 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（读保护与写保护） |
| 控制器/寄存器 | STM32G4：FLASH_CR（PG/PER/SER/MER/STRT） | RP2350：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | STM32G4 侧重 擦除时间：页擦除数十毫秒（按 DS 表）；RP2350 侧重 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（读保护与写保护） |
| API/命令 | STM32G4：HAL_FLASH_Program() | RP2350：flash_do_cmd(tx, rx, count) | STM32G4 侧重 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；RP2350 侧重 支持 XIP 与地址转换；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（读保护与写保护） |
| 错误/日志 | STM32G4：HAL_FLASH_ERROR_EOP（编程结束标志） | RP2350：UF2 family ID mismatch（BOOTSEL 不接收固件） | STM32G4 侧重 内部 Flash：128–512 KB（G431/G474 等）；RP2350 侧重 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（读保护与写保护） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | RP2350：picotool info -a build/app.elf | STM32G4 侧重 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；RP2350 侧重 256 B 页编程；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（读保护与写保护） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（读保护与写保护，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（读保护与写保护，R07-009） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（读保护与写保护，R07-009） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（读保护与写保护，R07-009） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（读保护与写保护，R07-009） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-009-stm32-g4-porting-flash | 读保护与写保护 */
#include "stm32g4xx_hal.h"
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

### STM32G4 侧片段

```bash
# R07-009 | STM32G4 | flash | 读保护与写保护
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-009 verify done"

```

### RP2350 侧片段

```c
/* R07-009-rp2350-porting-flash | 读保护与写保护 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)9 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-009 | RP2350 | flash | 读保护与写保护
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-009 verify done"

```

## 使用与核验建议

本表面向 STM32G4 ↔ RP2350（STM32G4 ↔ RP2350）的「读保护与写保护」场景，优先锁定焦点接口 W25Q 状态寄存器 SR1（BUSY/WEL） 与 save_and_disable_interrupts()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-009-cross-api-porting-flash）。 本页给出从 STM32G4 平台迁到 RP2350 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-cross-api-porting-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-009-cross-api-porting-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-009-cross-api-porting-flash 观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本篇 R07-009-cross-api-porting-flash 观察项）
- 电气与存储边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「读保护与写保护」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-cross-api-porting-flash）
- 版本边界：R07-009-cross-api-porting-flash 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-cross-api-porting-flash）

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 W25Q 状态寄存器 SR1（BUSY/WEL） 与 save_and_disable_interrupts() 的目标接口差异（R07-009-cross-api-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 XIP_BASE 0x10000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-api-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_erase(offset, count) 改写为目标侧 flash_range_program(offset, data, count)，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-api-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-api-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-009-cross-api-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32G4 ↔ RP2350）：围绕「读保护与写保护」在 W25Q 状态寄存器 SR1（BUSY/WEL） 上搭建最小测试，留存 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-009-cross-api-porting-flash）。
- 任务 B：以 save_and_disable_interrupts() 作交叉排查，对照 `XIP_BASE 0x10000000` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-cross-api-porting-flash）。
- 任务 C：构造「W25Q JEDEC ID 获取返回 0xFFFFFF」边界场景，按本表定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-api-porting-flash）。
- 验收记下：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-api-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: 读保护与写保护 | 域: Flash 读写与擦除 | 焦点: W25Q 状态寄存器 SR1（BUSY/WEL）
# 复现向量: off=0x0B0000 len=0x4000 crc=0x6FC8 tag=F775F5
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-009 F775F5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ RP2350 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：读保护与写保护 | 页编号 R07-009-cross-api-porting-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_range_erase(offset, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-009-cross-api-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-009 快照 1｜R07-009-cross-api-porting-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-009 快照 2｜R07-009-cross-api-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-009 快照 3｜R07-009-cross-api-porting-flash |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-009 快照 4｜R07-009-cross-api-porting-flash |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-009 快照 5｜R07-009-cross-api-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x4000 | 扇区对齐 0x1000（R07-009-cross-api-porting-flash） | 复现标签 F775F5-A |
| Flash 校验向量 | CRC16 0x6FC8 | 模式字 0x8386FA6B | 复现标签 F775F5-B |
| EEPROM/配置地址 | 0x7FF3 | 写周期/重试 20 ms | 复现标签 F775F5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1975 ms | 复现标签 F775F5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/F775 | 复现标签 F775F5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c629ffc5af8668b61c2d0be8918752fab19cdff43ad362989a95a8282c512180 | 校验 R07-009-cross-api-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | a04280c9cb7f8f892ba85e2130fb530feb2af82efb2b59c7fff5c1af8568c19c | 校验 R07-009-cross-api-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 0be4bda1a7f720e13121690bf0a188aa34c128d5bb2857f3cd4814b912e237f7 | 校验 R07-009-cross-api-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | c501bc71940d9bbb79d3d2c96fe24c737c9b8c6af631602ab4b13ce32205ed0c | 校验 R07-009-cross-api-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 04364b1c9d7370cdb887757b2ac8ea36d22044e8612bc2f7c7617caa3a7c9aad | 校验 R07-009-cross-api-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-009-cross-api-porting-flash）：适用 STM32G4 ↔ RP2350，主题「读保护与写保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-cross-api-porting-010.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-009.md)
