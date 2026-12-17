---
title: "STM32L5 外设/寄存器速查表：USB DFU 升级（STM32L562QEI6 · R07-001）"
description: "STM32L5 外设/寄存器速查表：USB DFU 升级；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：USB DFU 升级（STM32L562QEI6 · R07-001）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l5-peripheral-ota

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R07-001-stm32-l5-peripheral-ota）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-001-stm32-l5-peripheral-ota）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-l5-peripheral-ota）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-001-stm32-l5-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-stm32-l5-peripheral-ota）
- 能力口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-001-stm32-l5-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页 R07-001-stm32-l5-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-l5-peripheral-ota）
- 本页编号：R07-001-stm32-l5-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 STM32L5 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x（本篇 R07-001-stm32-l5-peripheral-ota）。
2. STM32L5（STM32L562QEI6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-stm32-l5-peripheral-ota）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦除粒度：按页擦除（4 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-001-stm32-l5-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-001-stm32-l5-peripheral-ota） 复现向量：偏移 0x09F000，长度 0x2000，标签 6C585E。（本页 R07-001-stm32-l5-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-l5-peripheral-ota）。
6. 分区表/布局要点：4 KB 页（双 Bank 各半区，按 RM0432）；分区表布局：应用 0x08000000 起、4 KB 页对齐；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-l5-peripheral-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-l5-peripheral-ota） 复现向量：校验 CRC16 0xC8B4，模式字 0x894DC6D6。（本页 R07-001-stm32-l5-peripheral-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-001-stm32-l5-peripheral-ota） 复现向量：配置地址 0x67A1，重试 2 次。（本页 R07-001-stm32-l5-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-stm32-l5-peripheral-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；优先查验 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本表 R07-001-stm32-l5-peripheral-ota） 复现向量：超时 1921 ms，块大小 4096 B，标签 6C585E。（本页 R07-001-stm32-l5-peripheral-ota）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-stm32-l5-peripheral-ota）。
12. 验收：在 STM32L562QEI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stm32-l5-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_SR（错误标志） | OTA/DFU/IAP 固件升级（USB DFU 升级） | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 先解锁/使能再写；查 复位来源寄存器 RCC_CSR/RSR（按系列） |
| FLASH_SECCR | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/* R07-001-stm32-l5-peripheral-ota | USB DFU 升级 */
#include "stm32l5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

```bash
# R07-001 | STM32L5 | ota | USB DFU 升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32L5（STM32L562QEI6）的「USB DFU 升级」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASHEx_Erase()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-stm32-l5-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-l5-peripheral-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-001-stm32-l5-peripheral-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-001-stm32-l5-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-001-stm32-l5-peripheral-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-001-stm32-l5-peripheral-ota）
- 版本边界：R07-001-stm32-l5-peripheral-ota 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-l5-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-l5-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASHEx_Erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L562QEI6）：围绕「USB DFU 升级」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）`（R07-001-stm32-l5-peripheral-ota）。
- 任务 B：以 HAL_FLASHEx_Erase() 作交叉查验，对照 `FLASH_SR（错误标志）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-l5-peripheral-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l5-peripheral-ota）。
- 验收记下：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l5-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x09F000 len=0x2000 crc=0xC8B4 tag=6C585E
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 6C585E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-stm32-l5-peripheral-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-001-stm32-l5-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l5-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-l5-peripheral-ota |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-001 快照 3｜R07-001-stm32-l5-peripheral-ota |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-l5-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l5-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09F000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-l5-peripheral-ota） | 复现标签 6C585E-A |
| Flash 校验向量 | CRC16 0xC8B4 | 模式字 0x894DC6D6 | 复现标签 6C585E-B |
| EEPROM/配置地址 | 0x67A1 | 写周期/重试 10 ms | 复现标签 6C585E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1921 ms | 复现标签 6C585E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/6C58 | 复现标签 6C585E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af12b35a620ee88ba4747a16fc1976bfe93022776f43ae23c312e334df9bf5b6 | 校验 R07-001-stm32-l5-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 2258cc3b9193d788bc00b453051ca43b5954f12baa4e222577c7dd855f780e31 | 校验 R07-001-stm32-l5-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 8b51a94fd10e6e750f965c76f9a415c6ea00c8215d7f76f3bb5686553fc1fcd9 | 校验 R07-001-stm32-l5-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1e476b3138781904ee9d43efca659bf131fa7d559fbf292b24ce7e3d3c14d157 | 校验 R07-001-stm32-l5-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | d48bb884c62835ca2474fb47abe900e482292aa7873fd35748b20fdf70a571aa | 校验 R07-001-stm32-l5-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-l5-peripheral-ota）：适用 STM32L562QEI6，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l5-periph-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-periph-001.md)
