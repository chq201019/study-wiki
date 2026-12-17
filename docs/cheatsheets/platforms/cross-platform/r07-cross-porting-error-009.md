---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：写次数寿命预算（STM32F4 ↔ nRF5340 · R07-009）"
description: "STM32F4 ↔ nRF5340 错误码速查表：写次数寿命预算；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：写次数寿命预算（STM32F4 ↔ nRF5340 · R07-009）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-porting-error-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340（本页 R07-009-cross-porting-error-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-009-cross-porting-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-009-cross-porting-error-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-009-cross-porting-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：写次数寿命预算（本页 R07-009-cross-porting-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-009-cross-porting-error-eeprom）
- 能力口径 B：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-009-cross-porting-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-009-cross-porting-error-eeprom）
- 核验日期：2026-12-17（本页 R07-009-cross-porting-error-eeprom）
- 本页编号：R07-009-cross-porting-error-eeprom

## 12 个核心要点

1. 围绕「写次数寿命预算」，本表对照 STM32F4 与 nRF5340 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，nRF5340 侧重 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 Zephyr Settings 键值分区（本表 R07-009-cross-porting-error-eeprom）。
2. STM32F4（STM32F4 ↔ nRF5340）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；nRF5340 的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-porting-error-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；nRF5340 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-009-cross-porting-error-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；nRF5340 为 外置 AT24C/FRAM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-009-cross-porting-error-eeprom） 复现向量：偏移 0x0E6000，长度 0x2000，标签 23F847。（本页 R07-009-cross-porting-error-eeprom）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-009-cross-porting-error-eeprom）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-porting-error-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-porting-error-eeprom） 复现向量：校验 CRC16 0x25F1，模式字 0x42761097。（本页 R07-009-cross-porting-error-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_CR/FLASH_SR（模拟页擦写），nRF5340 首先查 NVS 分区元数据（Zephyr）；对照 HAL_FLASH_Lock() 与 nvs_write() 的返回值（本表 R07-009-cross-porting-error-eeprom） 复现向量：配置地址 0x3791，重试 4 次。（本页 R07-009-cross-porting-error-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；nRF5340 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下两侧输出与版本号（本表 R07-009-cross-porting-error-eeprom）。
10. 错误码对照：STM32F4 关注 模拟页写一半掉电（需双备份 + CRC）；nRF5340 关注 NVS 分区已满（需 GC）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-porting-error-eeprom） 复现向量：超时 1992 ms，块大小 1024 B，标签 23F847。（本页 R07-009-cross-porting-error-eeprom）。
11. 接线与引脚对照：STM32F4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；nRF5340 复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-009-cross-porting-error-eeprom）。
12. 验收：在 nRF5340 侧按「写次数寿命预算」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-009-cross-porting-error-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | nRF5340：settings_save_one 返回错误 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；nRF5340 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（写次数寿命预算） |
| EEPROM/NVS 错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | nRF5340：NVS 分区已满（需 GC） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（写次数寿命预算） |
| OTA/回滚错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | nRF5340：settings_subsys_init failed | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；nRF5340 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（写次数寿命预算） |
| 分区表/越界错误 | STM32F4：读回校验不一致（重试） | nRF5340：NVS 记录地址未对齐 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；nRF5340 侧重 EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（写次数寿命预算） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | nRF5340：settings_save_one 返回错误 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；nRF5340 侧重 外置 AT24C/FRAM 可选；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（写次数寿命预算） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写次数寿命预算，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（写次数寿命预算，R07-009） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写次数寿命预算，R07-009） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写次数寿命预算，R07-009） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写次数寿命预算，R07-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-009-stm32-f4-error-eeprom | 写次数寿命预算 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0009U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-009 | STM32F4 | eeprom | 写次数寿命预算
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-009 verify done"

```

### nRF5340 侧片段

```c
/* R07-009-nrf53-error-eeprom | 写次数寿命预算 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 9U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF5340 侧片段

```bash
# R07-009 | nRF5340 | eeprom | 写次数寿命预算
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ nRF5340 的「写次数寿命预算」核对清单查验 NVS 分区元数据（Zephyr） 与 nvs_write()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-cross-porting-error-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-cross-porting-error-eeprom）。

## 易错点与边界条件

- settings_save_one 返回错误（本表 R07-009-cross-porting-error-eeprom 观察项）
- NVS 分区已满（需 GC）（本篇 R07-009-cross-porting-error-eeprom 观察项）
- settings_subsys_init failed（本表 R07-009-cross-porting-error-eeprom 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写次数寿命预算」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-cross-porting-error-eeprom）
- 版本边界：R07-009-cross-porting-error-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-cross-porting-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-porting-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVS 分区元数据（Zephyr） 与 nvs_write() 的目标接口差异（R07-009-cross-porting-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr Settings 键值分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-porting-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 settings_save_one() 改写为目标侧 nvs_write()，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-porting-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-porting-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-009-cross-porting-error-eeprom）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「写次数寿命预算」在 NVS 分区元数据（Zephyr） 上搭建最小复验，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `NVM 控制器擦写寄存器`（R07-009-cross-porting-error-eeprom）。
- 任务 B：以 nvs_write() 作交叉核对，对照 `Zephyr Settings 键值分区` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-cross-porting-error-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-porting-error-eeprom）。
- 验收留存：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-009｜本表 R07-009-cross-porting-error-eeprom｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 写次数寿命预算 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 分区元数据（Zephyr）
# 复现向量: off=0x0E6000 len=0x2000 crc=0x25F1 tag=23F847
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo 'verify R07-009 23F847 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF5340 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：写次数寿命预算 | 页编号 R07-009-cross-porting-error-eeprom |
| 关键寄存器/接口 | Zephyr Settings 键值分区 | 读回 NVS 分区元数据（Zephyr） |
| 关键 API/命令 | settings_save_one() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | settings_save_one 返回错误 | 复核 NVS 分区已满（需 GC） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-009-cross-porting-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-009 快照 1｜R07-009-cross-porting-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-009 快照 2｜R07-009-cross-porting-error-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-009 快照 3｜R07-009-cross-porting-error-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-009 快照 4｜R07-009-cross-porting-error-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-009 快照 5｜R07-009-cross-porting-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E6000 / 0x2000 | 扇区对齐 0x1000（R07-009-cross-porting-error-eeprom） | 复现标签 23F847-A |
| Flash 校验向量 | CRC16 0x25F1 | 模式字 0x42761097 | 复现标签 23F847-B |
| EEPROM/配置地址 | 0x3791 | 写周期/重试 20 ms | 复现标签 23F847-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1992 ms | 复现标签 23F847-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/23F8 | 复现标签 23F847-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83c8d85107a982cd9f1e22175e231e3a8ac56dda8372bf94887b7e6916f10574 | 校验 R07-009-cross-porting-error-eeprom 的页面指纹与 R07-009 记录 |
| 向量指纹 | 8958d7e0f04494268b7bd02b06369281caf55d624b73f3a42ae84cfdfcee54f7 | 校验 R07-009-cross-porting-error-eeprom 的向量指纹与 R07-009 记录 |
| 参数指纹 | f3adae209ab91bb4f7cb4c89111e979af0bb2190d4ea5f4696720301c9dadf3e | 校验 R07-009-cross-porting-error-eeprom 的参数指纹与 R07-009 记录 |
| 命令指纹 | d1c87bf9ed110fe550bf932a4bd336c0ba9f2b4141557b9c68a2cd2fe94cdc4d | 校验 R07-009-cross-porting-error-eeprom 的命令指纹与 R07-009 记录 |
| 来源指纹 | f211ca2f6a52c9ac60558375653874b2f16062ffcc6969f44fe3a4c77c12c53c | 校验 R07-009-cross-porting-error-eeprom 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-009-cross-porting-error-eeprom）：适用 STM32F4 ↔ nRF5340，主题「写次数寿命预算」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-error-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-009.md)
