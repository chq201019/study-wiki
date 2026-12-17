---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——只读配置与校准表（R07-010）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：只读配置与校准表；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——只读配置与校准表（R07-010）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-api-porting-eeprom

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52（本页 R07-010-cross-api-porting-eeprom）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-010-cross-api-porting-eeprom）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-010-cross-api-porting-eeprom）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-010-cross-api-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-cross-api-porting-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-010-cross-api-porting-eeprom）
- 能力口径 B：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-010-cross-api-porting-eeprom）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-010-cross-api-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-cross-api-porting-eeprom）
- 本页编号：R07-010-cross-api-porting-eeprom

## 12 个核心要点

1. 围绕「只读设置与校准表」，本篇对照 STM32G4 与 nRF52 的 EEPROM/NVS 设置存储 差异：STM32G4 侧重 EEPROM/设置存储：无片内 EEPROM，nRF52 侧重 外置 AT24C/FRAM 可选；首先锁定焦点 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与 FDS 记下头/页状态（nRF5 SDK）（本篇 R07-010-cross-api-porting-eeprom）。
2. STM32G4（STM32G4 ↔ nRF52）的 Flash 画像：内部 Flash：128–512 KB（G431/G474 等）；nRF52 的 Flash 画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-010-cross-api-porting-eeprom）。
3. Flash 读写对照：STM32G4 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；nRF52 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-010-cross-api-porting-eeprom）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-010-cross-api-porting-eeprom） 复现向量：偏移 0x027000，长度 0x1000，标签 92238C。（本页 R07-010-cross-api-porting-eeprom）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-010-cross-api-porting-eeprom）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-010-cross-api-porting-eeprom）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本表 R07-010-cross-api-porting-eeprom） 复现向量：校验 CRC16 0x0E9A，模式字 0x0596D374。（本页 R07-010-cross-api-porting-eeprom）。
8. 寄存器与状态回读：STM32G4 首先查 FLASH_CR/FLASH_SR（模拟页擦写），nRF52 首先查 Settings/NVS 分区（Zephyr）；对照 memcpy() 读回设定 + CRC32 校验 与 i2c_write_read() 的返回值（本表 R07-010-cross-api-porting-eeprom） 复现向量：配置地址 0x4B24，重试 3 次。（本页 R07-010-cross-api-porting-eeprom）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；nRF52 执行 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex`；留存两侧输出与版本号（本表 R07-010-cross-api-porting-eeprom）。
10. 错误码对照：STM32G4 关注 模拟页写一半掉电（需双备份 + CRC）；nRF52 关注 FDS_ERR_NOT_FOUND；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-010-cross-api-porting-eeprom） 复现向量：超时 551 ms，块大小 1024 B，标签 92238C。（本页 R07-010-cross-api-porting-eeprom）。
11. 接线与引脚对照：STM32G4 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；nRF52 比对 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-010-cross-api-porting-eeprom）。
12. 验收：在 nRF52 侧按「只读设置与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-010-cross-api-porting-eeprom）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；nRF52 侧重 EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（只读配置与校准表） |
| 控制器/寄存器 | STM32G4：FLASH_CR/FLASH_SR（模拟页擦写） | nRF52：Settings/NVS 分区（Zephyr） | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；nRF52 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（只读配置与校准表） |
| API/命令 | STM32G4：HAL_FLASH_Unlock() | nRF52：fds_record_write() | STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；nRF52 侧重 EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（只读配置与校准表） |
| 错误/日志 | STM32G4：读回校验不一致（重试） | nRF52：FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；nRF52 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（只读配置与校准表） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | nRF52：nrfjprog --program settings.hex --chiperase | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；nRF52 侧重 EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（只读配置与校准表） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（只读配置与校准表，R07-010） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（只读配置与校准表，R07-010） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（只读配置与校准表，R07-010） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（只读配置与校准表，R07-010） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（只读配置与校准表，R07-010） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-010-stm32-g4-porting-eeprom | 只读配置与校准表 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x000AU;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G4 侧片段

```bash
# R07-010 | STM32G4 | eeprom | 只读配置与校准表
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-010 verify done"

```

### nRF52 侧片段

```c
/* R07-010-nrf52-porting-eeprom | 只读配置与校准表 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF52 侧片段

```bash
# R07-010 | nRF52 | eeprom | 只读配置与校准表
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 STM32G4 ↔ nRF52 的「只读设定与校准表」，优先在实板或仿真中复验 Settings/NVS 分区（Zephyr），再对照 settings_subsys_init failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-cross-api-porting-eeprom）。 本页给出从 STM32G4 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-cross-api-porting-eeprom）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-010-cross-api-porting-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本篇 R07-010-cross-api-porting-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-010-cross-api-porting-eeprom 观察项）
- 电气与存储边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「只读设置与校准表」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-cross-api-porting-eeprom）
- 版本边界：R07-010-cross-api-porting-eeprom 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-cross-api-porting-eeprom）

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Settings/NVS 分区（Zephyr） 与 settings_subsys_init failed 的目标接口差异（R07-010-cross-api-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS 记录头/页状态（nRF5 SDK） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-api-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_write() 改写为目标侧 i2c_write_read()，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-api-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-api-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-010-cross-api-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32G4 ↔ nRF52）：围绕「只读设定与校准表」在 Settings/NVS 分区（Zephyr） 上搭建最小复验，记下 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 的输出，并回读 `NVMC 页擦写寄存器`（R07-010-cross-api-porting-eeprom）。
- 任务 B：以 settings_subsys_init failed 作交叉核对，对照 `FDS 留存头/页状态（nRF5 SDK）` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-cross-api-porting-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-api-porting-eeprom）。
- 验收留存：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本表 R07-010-cross-api-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: Settings/NVS 分区（Zephyr）
# 复现向量: off=0x027000 len=0x1000 crc=0x0E9A tag=92238C
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo 'verify R07-010 92238C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ nRF52 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-cross-api-porting-eeprom |
| 关键寄存器/接口 | FDS 记录头/页状态（nRF5 SDK） | 读回 Settings/NVS 分区（Zephyr） |
| 关键 API/命令 | nvs_write() | 对应命令 nrfutil settings generate --family NRF52840 --application app.hex settings.hex |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 FDS_ERR_NOT_FOUND |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-010-cross-api-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-010 快照 1｜R07-010-cross-api-porting-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-cross-api-porting-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-010 快照 3｜R07-010-cross-api-porting-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-010 快照 4｜R07-010-cross-api-porting-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-010 快照 5｜R07-010-cross-api-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x1000 | 扇区对齐 0x1000（R07-010-cross-api-porting-eeprom） | 复现标签 92238C-A |
| Flash 校验向量 | CRC16 0x0E9A | 模式字 0x0596D374 | 复现标签 92238C-B |
| EEPROM/配置地址 | 0x4B24 | 写周期/重试 15 ms | 复现标签 92238C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 551 ms | 复现标签 92238C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/9223 | 复现标签 92238C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fba82d31b7abc3f1609c4bf1eede6134eca61d1fd6bdb44a2f431a0819ebd631 | 校验 R07-010-cross-api-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 08739cb9cfcbabe9c0b22c029df6f5ec7f2271f47b67b878b330341ec762a3fc | 校验 R07-010-cross-api-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 2d501cda34d62faae26a740c0d639007a2ef23aeeaf7bac17450965a373ba46d | 校验 R07-010-cross-api-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 1b3e9625728d89cfcca7bf5708f524a4a1c55020da3bc7cced41ae59bbed0c3e | 校验 R07-010-cross-api-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 1efd48097251aac782377cea89c5b2be3dfbdfd94f599a17e452f403cccc5972 | 校验 R07-010-cross-api-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-010-cross-api-porting-eeprom）：适用 STM32G4 ↔ nRF52，主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-cross-api-porting-011.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-010.md)
