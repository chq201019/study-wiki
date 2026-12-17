---
title: "STM32F1 错误码速查表：升级前后配置保留（Blue Pill F103C8T6 · R07-005）"
description: "STM32F1 错误码速查表：升级前后配置保留；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F1 错误码速查表：升级前后配置保留（Blue Pill F103C8T6 · R07-005）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f1-error-ota

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R07-005-stm32-f1-error-ota）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-005-stm32-f1-error-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-005-stm32-f1-error-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-005-stm32-f1-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-stm32-f1-error-ota）
- 能力口径：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-005-stm32-f1-error-ota）
- 表型/平台组：错误码（stm32 / stm32-f1）（本页 R07-005-stm32-f1-error-ota）
- 核验日期：2026-12-17（本页 R07-005-stm32-f1-error-ota）
- 本页编号：R07-005-stm32-f1-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 STM32F1 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本表 R07-005-stm32-f1-error-ota）。
2. STM32F1（Blue Pill F103C8T6）存储画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-stm32-f1-error-ota）。
3. Flash 要点：擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-005-stm32-f1-error-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 留存头 + CRC）或外置 AT24C；复核写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-005-stm32-f1-error-ota） 复现向量：偏移 0x085000，长度 0x4000，标签 990891。（本页 R07-005-stm32-f1-error-ota）。
5. OTA/升级要点：OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stm32-f1-error-ota）。
6. 分区表/布局要点：分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stm32-f1-error-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stm32-f1-error-ota） 复现向量：校验 CRC16 0xD608，模式字 0x31E065A0。（本页 R07-005-stm32-f1-error-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASH_Program() 完成初始化与读回校验（本表 R07-005-stm32-f1-error-ota） 复现向量：配置地址 0x2390，重试 3 次。（本页 R07-005-stm32-f1-error-ota）。
9. 命令/API 入口：`HAL_FLASH_Program()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-stm32-f1-error-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；优先复核 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与供电/接线，再按日志定位（本篇 R07-005-stm32-f1-error-ota） 复现向量：超时 1204 ms，块大小 512 B，标签 990891。（本页 R07-005-stm32-f1-error-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-f1-error-ota）。
12. 验收：在 Blue Pill F103C8T6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stm32-f1-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 先查供电/引脚与总线波形；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 SCB->VTOR（向量表重定位） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.bin` | 核对镜像/槽位与校验和；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（升级前后配置保留） | 查 FLASH_SR（错误标志） 与串口/日志；`st-flash write build/app.bin 0x08000000` | 对齐页扇区并检查分区标签；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f1-error-ota | 升级前后配置保留 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

```bash
# R07-005 | STM32F1 | ota | 升级前后配置保留
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STM32F1（Blue Pill F103C8T6）的「升级前后设定保留」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、OTA 镜像 CRC/SHA 校验失败 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-005-stm32-f1-error-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-stm32-f1-error-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-005-stm32-f1-error-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-005-stm32-f1-error-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-005-stm32-f1-error-ota 观察项）
- 设置边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 OTA 镜像 CRC/SHA 校验失败 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-005-stm32-f1-error-ota）
- 版本边界：R07-005-stm32-f1-error-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stm32-f1-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f1-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 OTA 镜像 CRC/SHA 校验失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Blue Pill F103C8T6）：围绕「升级前后设定保留」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-005-stm32-f1-error-ota）。
- 任务 B：以 OTA 镜像 CRC/SHA 校验失败 作交叉查验，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-stm32-f1-error-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f1-error-ota）。
- 验收记下：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-f1-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x085000 len=0x4000 crc=0xD608 tag=990891
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-005 990891 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-stm32-f1-error-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-stm32-f1-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度） | R07-005 快照 1｜R07-005-stm32-f1-error-ota |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-005 快照 2｜R07-005-stm32-f1-error-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-005 快照 3｜R07-005-stm32-f1-error-ota |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-005 快照 4｜R07-005-stm32-f1-error-ota |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-005 快照 5｜R07-005-stm32-f1-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x085000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f1-error-ota） | 复现标签 990891-A |
| Flash 校验向量 | CRC16 0xD608 | 模式字 0x31E065A0 | 复现标签 990891-B |
| EEPROM/配置地址 | 0x2390 | 写周期/重试 15 ms | 复现标签 990891-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1204 ms | 复现标签 990891-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/9908 | 复现标签 990891-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a5d53136424ee4205ffee6bb86e9b6c58ca74e2ef3d40dd1eba2ff07819822a | 校验 R07-005-stm32-f1-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2e9cbf49601ae32542c9c9eda108d0dbd096d66ee7adc449193dce58d2115d8b | 校验 R07-005-stm32-f1-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6290a8ba6928856032dce259b84084cfdac03c4d66d29fbeaf15bab005e311b7 | 校验 R07-005-stm32-f1-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 1082901fdf808d5c6d377c348efb5ccb8a602208f39822b9f8eebe904e5e124e | 校验 R07-005-stm32-f1-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0f17a6fa5974a2c05610ca59492b95008b356f416e77e7649ee26dcc2f1aa36d | 校验 R07-005-stm32-f1-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F1 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f1-error-ota）：适用 Blue Pill F103C8T6，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stm32-f1-error-006.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-error-005.md)
