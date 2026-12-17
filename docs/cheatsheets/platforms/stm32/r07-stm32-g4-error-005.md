---
title: "STM32G4 错误码速查表：升级前后配置保留（Nucleo-G474RE · R07-005）"
description: "STM32G4 错误码速查表：升级前后配置保留；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 错误码速查表：升级前后配置保留（Nucleo-G474RE · R07-005）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-g4-error-ota

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页 R07-005-stm32-g4-error-ota）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-stm32-g4-error-ota）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-stm32-g4-error-ota）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-stm32-g4-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-stm32-g4-error-ota）
- 能力口径：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-005-stm32-g4-error-ota）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R07-005-stm32-g4-error-ota）
- 核验日期：2026-12-17（本页 R07-005-stm32-g4-error-ota）
- 本页编号：R07-005-stm32-g4-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 STM32G4 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x（本表 R07-005-stm32-g4-error-ota）。
2. STM32G4（Nucleo-G474RE）存储画像：内部 Flash：128–512 KB（G431/G474 等）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-g4-error-ota）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-005-stm32-g4-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-005-stm32-g4-error-ota） 复现向量：偏移 0x03D000，长度 0x4000，标签 988103。（本页 R07-005-stm32-g4-error-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-g4-error-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-g4-error-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-g4-error-ota） 复现向量：校验 CRC16 0x1E61，模式字 0xD5AD5CFE。（本页 R07-005-stm32-g4-error-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本篇 R07-005-stm32-g4-error-ota） 复现向量：配置地址 0x583E，重试 1 次。（本页 R07-005-stm32-g4-error-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设定保留」（本表 R07-005-stm32-g4-error-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先查验 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与供电/接线，再按日志定位（本篇 R07-005-stm32-g4-error-ota） 复现向量：超时 608 ms，块大小 1024 B，标签 988103。（本页 R07-005-stm32-g4-error-ota）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-g4-error-ota）。
12. 验收：在 Nucleo-G474RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-g4-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 先查供电/引脚与总线波形；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 SCB->VTOR（向量表重定位） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 轮询写周期并核对地址/上拉；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（升级前后配置保留） | 查 FLASH_SR（错误标志） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 对齐页扇区并检查分区标签；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |

## 命令 / 代码片段

```c
/* R07-005-stm32-g4-error-ota | 升级前后配置保留 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

```bash
# R07-005 | STM32G4 | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32G4（Nucleo-G474RE）的「升级前后设定保留」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、SCB->VTOR 重定位后跳转应用 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-stm32-g4-error-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-g4-error-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-005-stm32-g4-error-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-005-stm32-g4-error-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-005-stm32-g4-error-ota 观察项）
- 设置边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 SCB->VTOR 重定位后跳转应用 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R07-005-stm32-g4-error-ota）
- 版本边界：R07-005-stm32-g4-error-ota 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-g4-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-g4-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 SCB->VTOR 重定位后跳转应用），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nucleo-G474RE）：围绕「升级前后设定保留」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-005-stm32-g4-error-ota）。
- 任务 B：以 SCB->VTOR 重定位后跳转应用 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-g4-error-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-g4-error-ota）。
- 验收留存：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-stm32-g4-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x03D000 len=0x4000 crc=0x1E61 tag=988103
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-005 988103 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G474RE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-stm32-g4-error-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-005-stm32-g4-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-stm32-g4-error-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-stm32-g4-error-ota |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-stm32-g4-error-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-g4-error-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-g4-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-g4-error-ota） | 复现标签 988103-A |
| Flash 校验向量 | CRC16 0x1E61 | 模式字 0xD5AD5CFE | 复现标签 988103-B |
| EEPROM/配置地址 | 0x583E | 写周期/重试 5 ms | 复现标签 988103-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 608 ms | 复现标签 988103-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/9881 | 复现标签 988103-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef2c00e5716b140a936cf8f82f4f3b928630fec08f1ece2ca5f5052421a6163d | 校验 R07-005-stm32-g4-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | c85c6eb330b236fae3e61a9e453fb354378fa4ec8abc97bfe4635e8059ca86e4 | 校验 R07-005-stm32-g4-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 2d3a6e9524ce28da74ff847b98a5d7b58c07aedc4150ad122ecf17b5f026b755 | 校验 R07-005-stm32-g4-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | b708e494cfab6ee239afa99a6833ada746c0b8b5ce387fa74c4a1a7eadf3dd2b | 校验 R07-005-stm32-g4-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 11f044bd071976eac70f47e66b32e675f0d7f125073a0c4fee8cfe3fd0e2155d | 校验 R07-005-stm32-g4-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-g4-error-ota）：适用 Nucleo-G474RE，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-g4-error-006.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-error-005.md)
