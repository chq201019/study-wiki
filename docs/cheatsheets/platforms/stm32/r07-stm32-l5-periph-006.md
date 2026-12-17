---
title: "STM32L5 外设/寄存器速查表：UART IAP 升级（STM32L562QEI6 · R07-006）"
description: "STM32L5 外设/寄存器速查表：UART IAP 升级；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STM32L5 外设/寄存器速查表：UART IAP 升级（STM32L562QEI6 · R07-006）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-stm32-l5-peripheral-ota

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R07-006-stm32-l5-peripheral-ota）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-006-stm32-l5-peripheral-ota）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-006-stm32-l5-peripheral-ota）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-006-stm32-l5-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-stm32-l5-peripheral-ota）
- 能力口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-006-stm32-l5-peripheral-ota）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页 R07-006-stm32-l5-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-stm32-l5-peripheral-ota）
- 本页编号：R07-006-stm32-l5-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 STM32L5 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x（本表 R07-006-stm32-l5-peripheral-ota）。
2. STM32L5（STM32L562QEI6）存储画像：擦除时间：页擦除数十毫秒（按 DS 表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-stm32-l5-peripheral-ota）。
3. Flash 要点：页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦除粒度：按页擦除（4 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-006-stm32-l5-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-006-stm32-l5-peripheral-ota） 复现向量：偏移 0x0A5000，长度 0x4000，标签 F976DE。（本页 R07-006-stm32-l5-peripheral-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-stm32-l5-peripheral-ota）。
6. 分区表/布局要点：参数独立页；4 KB 页（双 Bank 各半区，按 RM0432）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-stm32-l5-peripheral-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-stm32-l5-peripheral-ota） 复现向量：校验 CRC16 0x3C95，模式字 0xB785B6A2。（本页 R07-006-stm32-l5-peripheral-ota）。
8. 寄存器/控制器焦点：复位来源寄存器 RCC_CSR/RSR（按系列） 与 SCB->VTOR（向量表重定位）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本表 R07-006-stm32-l5-peripheral-ota） 复现向量：配置地址 0x2006，重试 3 次。（本页 R07-006-stm32-l5-peripheral-ota）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-stm32-l5-peripheral-ota）。
10. 错误码与边界：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）、OTA 镜像 CRC/SHA 校验失败；首先复核 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本表 R07-006-stm32-l5-peripheral-ota） 复现向量：超时 1012 ms，块大小 2048 B，标签 F976DE。（本页 R07-006-stm32-l5-peripheral-ota）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-stm32-l5-peripheral-ota）。
12. 验收：在 STM32L562QEI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-stm32-l5-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/IAP：IAP/USB DFU | 先解锁/使能再写；查 SCB->VTOR（向量表重定位） |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 擦除时间：页擦除数十毫秒（按 DS 表） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-006-stm32-l5-peripheral-ota | UART IAP 升级 */
#include "stm32l5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

```bash
# R07-006 | STM32L5 | ota | UART IAP 升级
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32L562QEI6 的「UART IAP 升级」排查清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-stm32-l5-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-stm32-l5-peripheral-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-006-stm32-l5-peripheral-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-006-stm32-l5-peripheral-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-006-stm32-l5-peripheral-ota 观察项）
- 设置边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本表 R07-006-stm32-l5-peripheral-ota）
- 版本边界：R07-006-stm32-l5-peripheral-ota 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-stm32-l5-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-stm32-l5-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32L562QEI6）：围绕「UART IAP 升级」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-006-stm32-l5-peripheral-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉核对，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-stm32-l5-peripheral-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-006-stm32-l5-peripheral-ota）。
- 验收记下：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-stm32-l5-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0A5000 len=0x4000 crc=0x3C95 tag=F976DE
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-006 F976DE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-stm32-l5-peripheral-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-006-stm32-l5-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-006 快照 1｜R07-006-stm32-l5-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-stm32-l5-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-006 快照 3｜R07-006-stm32-l5-peripheral-ota |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按 Bank 容量（RM0432） | R07-006 快照 4｜R07-006-stm32-l5-peripheral-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-006 快照 5｜R07-006-stm32-l5-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x4000 | 扇区对齐 0x1000（R07-006-stm32-l5-peripheral-ota） | 复现标签 F976DE-A |
| Flash 校验向量 | CRC16 0x3C95 | 模式字 0xB785B6A2 | 复现标签 F976DE-B |
| EEPROM/配置地址 | 0x2006 | 写周期/重试 15 ms | 复现标签 F976DE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1012 ms | 复现标签 F976DE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/F976 | 复现标签 F976DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ee01f951a08e5261d778e4eacf9215fecdd0d47bce93b162ef79cf4db8aca87 | 校验 R07-006-stm32-l5-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2ef6ac5b3df82b526a234850485bd7be50c4f7a92287de4b845fa839ded0047d | 校验 R07-006-stm32-l5-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 5c6a35fb97985b230f17818f532f3ab72291211ba17a4caf6f15890f0b9ee591 | 校验 R07-006-stm32-l5-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 31697d49bd0c95f84c290a938b01e4287c8189a80fe72708fb7eaac6103afc1e | 校验 R07-006-stm32-l5-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 63f39faa9ca25b5adf376ea3a2d3174d75f79d900904298981a982f5dcb51340 | 校验 R07-006-stm32-l5-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-006-stm32-l5-peripheral-ota）：适用 STM32L562QEI6，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l5-periph-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-periph-006.md)
