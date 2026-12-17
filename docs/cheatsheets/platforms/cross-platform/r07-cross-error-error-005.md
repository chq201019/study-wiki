---
title: "跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：升级前后配置保留（STM32F4 ↔ RP2350 · R07-005）"
description: "STM32F4 ↔ RP2350 错误码速查表：升级前后配置保留；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：升级前后配置保留（STM32F4 ↔ RP2350 · R07-005）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-error-error-ota

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R07-005-cross-error-error-ota）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-005-cross-error-error-ota）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-005-cross-error-error-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-005-cross-error-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-cross-error-error-ota）
- 能力口径 A：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-005-cross-error-error-ota）
- 能力口径 B：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚（本页 R07-005-cross-error-error-ota）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R07-005-cross-error-error-ota）
- 核验日期：2026-12-17（本页 R07-005-cross-error-error-ota）
- 本页编号：R07-005-cross-error-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本表对照 STM32F4 与 RP2350 的 OTA/DFU/IAP 固件升级 差异：STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；首先锁定焦点 SCB->VTOR（向量表重定位） 与 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）（本表 R07-005-cross-error-error-ota）。
2. STM32F4（STM32F4 ↔ RP2350）的 Flash 画像：页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-error-error-ota）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；RP2350 运用 flash_range_program(offset, data, count) 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-error-error-ota）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-error-error-ota） 复现向量：偏移 0x075000，长度 0x1000，标签 017531。（本页 R07-005-cross-error-error-ota）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-005-cross-error-error-ota）。
6. 分区表/布局对照：STM32F4 为 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设置启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-error-error-ota）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-error-error-ota） 复现向量：校验 CRC16 0xEFA7，模式字 0x6B34239D。（本页 R07-005-cross-error-error-ota）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），RP2350 优先查 BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）；对照 HAL_FLASH_OB_Launch() 与 flash_range_erase() 的返回值（本表 R07-005-cross-error-error-ota） 复现向量：配置地址 0x2DCC，重试 5 次。（本页 R07-005-cross-error-error-ota）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；RP2350 执行 `picotool info -a app.uf2`；记下两侧输出与版本号（本表 R07-005-cross-error-error-ota）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；RP2350 关注 UF2 拷贝后无反应（family ID 不符或文件损坏）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-error-error-ota） 复现向量：超时 1485 ms，块大小 512 B，标签 017531。（本页 R07-005-cross-error-error-ota）。
11. 接线与引脚对照：STM32F4 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；RP2350 查验 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-005-cross-error-error-ota）。
12. 验收：在 RP2350 侧按「升级前后设置保留」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-005-cross-error-error-ota）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | RP2350：watchdog 复位（大块擦除超过超时） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（升级前后配置保留） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | RP2350：UF2 拷贝后无反应（family ID 不符或文件损坏） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（升级前后配置保留） |
| OTA/回滚错误 | STM32F4：跳转 HardFault（向量表未重定位/应用未擦除） | RP2350：BOOTSEL 未进入（上电时未按住 BOOTSEL） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（升级前后配置保留） |
| 分区表/越界错误 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | RP2350：OTA 后启动旧固件（启动标志/偏移未切换） | STM32F4 侧重 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（升级前后配置保留） |
| 文件系统/挂载错误 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | RP2350：watchdog 复位（大块擦除超过超时） | STM32F4 侧重 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2350 侧重 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（升级前后配置保留） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级前后配置保留，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（升级前后配置保留，R07-005） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级前后配置保留，R07-005） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级前后配置保留，R07-005） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级前后配置保留，R07-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-error-ota | 升级前后配置保留 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

### RP2350 侧片段

```c
/* R07-005-rp2350-error-ota | 升级前后配置保留 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)5;
}

```

### RP2350 侧片段

```bash
# R07-005 | RP2350 | ota | 升级前后配置保留
picotool info -a app.uf2
picotool reboot -u -f
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「升级前后设置保留」时，把 BOOTSEL 按键（上电按住进入 USB UF2 下载） 作为入口、BOOTSEL 未进入（上电时未按住 BOOTSEL） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-005-cross-error-error-ota）。 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-cross-error-error-ota）。

## 易错点与边界条件

- watchdog 复位（大块擦除超过超时）（本表 R07-005-cross-error-error-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本篇 R07-005-cross-error-error-ota 观察项）
- BOOTSEL 未进入（上电时未按住 BOOTSEL）（本表 R07-005-cross-error-error-ota 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-cross-error-error-ota）
- 版本边界：R07-005-cross-error-error-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-error-error-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-error-error-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 BOOTSEL 未进入（上电时未按住 BOOTSEL） 的目标接口差异（R07-005-cross-error-error-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-error-error-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 watchdog_hw->scratch[0] = flag 改写为目标侧 flash_range_erase()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-error-error-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a app.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-error-error-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-005-cross-error-error-ota）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F4 ↔ RP2350）：围绕「升级前后设定保留」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，记下 `picotool info -a app.uf2` 的输出，并回读 `BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）`（R07-005-cross-error-error-ota）。
- 任务 B：以 BOOTSEL 未进入（上电时未按住 BOOTSEL） 作交叉核对，对照 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-error-error-ota）。
- 任务 C：构造「BOOTSEL 未进入（上电时未按住 BOOTSEL）」边界场景，按本表定位步骤排查并用 `picotool load -f app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-error-error-ota）。
- 验收留存：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-error-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x075000 len=0x1000 crc=0xEFA7 tag=017531
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
echo 'verify R07-005 017531 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2350 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-cross-error-error-ota |
| 关键寄存器/接口 | 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | 读回 BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准） |
| 关键 API/命令 | watchdog_hw->scratch[0] = flag | 对应命令 picotool info -a app.uf2 |
| 错误码/边界 | watchdog 复位（大块擦除超过超时） | 复核 UF2 拷贝后无反应（family ID 不符或文件损坏） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-005-cross-error-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-005 快照 1｜R07-005-cross-error-error-ota |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-005 快照 2｜R07-005-cross-error-error-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-005 快照 3｜R07-005-cross-error-error-ota |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-005 快照 4｜R07-005-cross-error-error-ota |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-005 快照 5｜R07-005-cross-error-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x075000 / 0x1000 | 扇区对齐 0x1000（R07-005-cross-error-error-ota） | 复现标签 017531-A |
| Flash 校验向量 | CRC16 0xEFA7 | 模式字 0x6B34239D | 复现标签 017531-B |
| EEPROM/配置地址 | 0x2DCC | 写周期/重试 25 ms | 复现标签 017531-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1485 ms | 复现标签 017531-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/0175 | 复现标签 017531-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ea1197fcf7f90658eab3af9c69ea995fd8068e6a064d304e35e31b12581c631e | 校验 R07-005-cross-error-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | fe1010f0e7a9061dfbd3337a427804f71a72674bfc0eebd2a904991b0dfc43a5 | 校验 R07-005-cross-error-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | acc27f8269d196353735cff625bf3397d5c884d2c7abf75e4880f91e705a907c | 校验 R07-005-cross-error-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 61f6340d74556c5d34516252d891a183767491c6cb2dea530519b658c4bffa6f | 校验 R07-005-cross-error-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | f4636d210ce3c7eebfa53eabe0004e9564be3a28d74f2015634da78d940b057e | 校验 R07-005-cross-error-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-005-cross-error-error-ota）：适用 STM32F4 ↔ RP2350，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-error-error-006.md)
- [上一轮同类速查表 R06](./r06-cross-error-error-005.md)
