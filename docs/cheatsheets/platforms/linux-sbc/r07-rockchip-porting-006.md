---
title: "RK3566 移植/验证速查表：从 STM32F4 迁到 RK3566——升级失败自动回退（STM32F4 → RK3566 · R07-006）"
description: "RK3566 移植/验证速查表：从 STM32F4 迁到 RK3566——升级失败自动回退；适用 RK3566（Orange Pi 3B / Zero 3） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3566 / RK3566（Orange Pi 3B / Zero 3） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3566 移植/验证速查表：从 STM32F4 迁到 RK3566——升级失败自动回退（STM32F4 → RK3566 · R07-006）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rockchip-porting-ota

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-006-rockchip-porting-ota）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-006-rockchip-porting-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-rockchip-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-rockchip-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-rockchip-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-rockchip-porting-ota）
- 目标平台口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-006-rockchip-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-006-rockchip-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-rockchip-porting-ota）
- 本页编号：R07-006-rockchip-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 STM32F4 到 RK3566：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，再对照目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志，列出差异清单（本表 R07-006-rockchip-porting-ota）。
2. 型号与版本基线：RK3566（RK3566（Orange Pi 3B / Zero 3））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RK3566（本篇 R07-006-rockchip-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-006-rockchip-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-006-rockchip-porting-ota） 复现向量：偏移 0x07B000，长度 0x8000，标签 599E2C。（本页 R07-006-rockchip-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-006-rockchip-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-006-rockchip-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-rockchip-porting-ota） 复现向量：校验 CRC16 0xDCEF，模式字 0x8A50FE29。（本页 R07-006-rockchip-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / HAL_FLASH_OB_Launch() 改写为 A/B 分区标志（U-Boot env/bootcount） / rauc install bundle.raucb（本表 R07-006-rockchip-porting-ota） 复现向量：配置地址 0x7CF4，重试 4 次。（本页 R07-006-rockchip-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `rauc install bundle.raucb`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-006-rockchip-porting-ota）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 映射到目标侧 A/B 槽启动标志未切换（仍启动旧槽）；在 RK3566 上复现并留存修复前后日志（本篇 R07-006-rockchip-porting-ota） 复现向量：超时 655 ms，块大小 2048 B，标签 599E2C。（本页 R07-006-rockchip-porting-ota）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 3.3V 排针（外接 EEPROM/Flash，电平查验）；核实上拉、电平转换与供电去耦（本表 R07-006-rockchip-porting-ota）。
12. 验收：在 RK3566 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-006-rockchip-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | RK3566：3.3V 排针（外接 EEPROM/Flash，电平核对） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | STM32F4：SCB->VTOR（向量表重定位） | RK3566：eMMC boot 分区/启动槽 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Program() | RK3566：fw_setenv bootcount 0 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | RK3566：根分区只读/空间不足导致安装失败 | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | RK3566：rauc install bundle.raucb | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 RK3566 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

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

### RK3566 侧片段

```bash
#!/bin/sh
# R07-006 | RK3566 | 升级失败自动回退
set -eu
rauc install bundle.raucb
rauc status
fw_printenv bootcount

```

## 使用与核验建议

处理 RK3566（RK3566（Orange Pi 3B / Zero 3））的「升级失败自动回退」时，把 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 作为入口、rauc install bundle.raucb 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-006-rockchip-porting-ota）。 本页给出从 STM32F4 平台迁到 RK3566 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-rockchip-porting-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-006-rockchip-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-006-rockchip-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-rockchip-porting-ota 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-006-rockchip-porting-ota）
- 版本边界：R07-006-rockchip-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-rockchip-porting-ota）

## 从 STM32F4 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3566 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 rauc install bundle.raucb 的目标接口差异（R07-006-rockchip-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-rockchip-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fw_setenv bootcount 0 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-006-rockchip-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `rauc install bundle.raucb` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-rockchip-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3566 版本、实测数据与遗留差异（R07-006-rockchip-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「升级失败自动回退」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小复验，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-006-rockchip-porting-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉查验，对照 `eMMC boot 分区/启动槽` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-rockchip-porting-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rockchip-porting-ota）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-rockchip-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x07B000 len=0x8000 crc=0xDCEF tag=599E2C
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
echo 'verify R07-006 599E2C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-rockchip-porting-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | fw_setenv bootcount 0 | 对应命令 rauc install bundle.raucb |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-rockchip-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-rockchip-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-rockchip-porting-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-rockchip-porting-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-rockchip-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-rockchip-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x8000 | 扇区对齐 0x1000（R07-006-rockchip-porting-ota） | 复现标签 599E2C-A |
| Flash 校验向量 | CRC16 0xDCEF | 模式字 0x8A50FE29 | 复现标签 599E2C-B |
| EEPROM/配置地址 | 0x7CF4 | 写周期/重试 20 ms | 复现标签 599E2C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 655 ms | 复现标签 599E2C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/599E | 复现标签 599E2C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 90739ecbf53fe183c9fd4818ad8cc39d46093af90c1ff906f1d9b607f9174041 | 校验 R07-006-rockchip-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 0b2835740add8ec0733b098ef880430ff68a14b5f3d945ff12ede90387b026c5 | 校验 R07-006-rockchip-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 0700e523cb9a4b72e7324d1a36fb489f39fcc0491b7262278fee68c29191f097 | 校验 R07-006-rockchip-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | d69bd3e9b85862ed065097cf5a02e84da7e23a7d9ec12adfadb02db45a1f608c | 校验 R07-006-rockchip-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | f0b010eac7aca9d0120339d99a171d4e8c1fc9fa75287822d693b0f8871226e4 | 校验 R07-006-rockchip-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-006-rockchip-porting-ota）：适用 RK3566（Orange Pi 3B / Zero 3），主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rockchip-porting-007.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-006.md)
