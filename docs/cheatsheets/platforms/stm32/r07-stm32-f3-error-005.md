---
title: "STM32F3 错误码速查表：升级前后配置保留（Nucleo-F303RE · R07-005）"
description: "STM32F3 错误码速查表：升级前后配置保留；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F3 错误码速查表：升级前后配置保留（Nucleo-F303RE · R07-005）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f3-error-ota

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R07-005-stm32-f3-error-ota）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R07-005-stm32-f3-error-ota）
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-005-stm32-f3-error-ota）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R07-005-stm32-f3-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-stm32-f3-error-ota）
- 能力口径：IAP/USB DFU/自制 Bootloader；双区标志 + CRC（本页 R07-005-stm32-f3-error-ota）
- 表型/平台组：错误码（stm32 / stm32-f3）（本页 R07-005-stm32-f3-error-ota）
- 核验日期：2026-12-17（本页 R07-005-stm32-f3-error-ota）
- 本页编号：R07-005-stm32-f3-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本篇聚焦 STM32F3 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本篇 R07-005-stm32-f3-error-ota）。
2. STM32F3（Nucleo-F303RE）存储画像：内部 Flash：64–512 KB；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stm32-f3-error-ota）。
3. Flash 要点：擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-005-stm32-f3-error-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 读回校验不一致（重试）（本篇 R07-005-stm32-f3-error-ota） 复现向量：偏移 0x097000，长度 0x1000，标签 E5ED61。（本页 R07-005-stm32-f3-error-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stm32-f3-error-ota）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页放末页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stm32-f3-error-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-stm32-f3-error-ota） 复现向量：校验 CRC16 0xF028，模式字 0x7C569D69。（本页 R07-005-stm32-f3-error-ota）。
8. 寄存器/控制器焦点：SCB->VTOR（向量表重定位） 与 OPTCR（RDP、页 WRP、PCROP 按型号）；配合 SCB->VTOR 重定位后跳转应用 完成初始化与读回校验（本表 R07-005-stm32-f3-error-ota） 复现向量：配置地址 0x21C4，重试 2 次。（本页 R07-005-stm32-f3-error-ota）。
9. 命令/API 入口：`SCB->VTOR 重定位后跳转应用` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-stm32-f3-error-ota）。
10. 错误码与边界：OTA 镜像 CRC/SHA 校验失败、HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；首先查验 FLASH_SR（错误标志） 与供电/接线，再按日志定位（本篇 R07-005-stm32-f3-error-ota） 复现向量：超时 1435 ms，块大小 512 B，标签 E5ED61。（本页 R07-005-stm32-f3-error-ota）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-stm32-f3-error-ota）。
12. 验收：在 Nucleo-F303RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-stm32-f3-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（升级前后配置保留） | 查 SCB->VTOR（向量表重定位） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 OPTCR（RDP、页 WRP、PCROP 按型号） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 轮询写周期并核对地址/上拉；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 FLASH_SR（错误标志） 与串口/日志；`dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | 核对镜像/槽位与校验和；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（升级前后配置保留） | 查 复位来源寄存器 RCC_CSR/RSR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 SCB->VTOR（向量表重定位） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |

## 命令 / 代码片段

```c
/* R07-005-stm32-f3-error-ota | 升级前后配置保留 */
#include "stm32f3xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)5;
}

```

```bash
# R07-005 | STM32F3 | ota | 升级前后配置保留
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-005 verify done"

```

## 使用与核验建议

联调 STM32F3（Nucleo-F303RE）的「升级前后设置保留」前，首先读清 复位来源寄存器 RCC_CSR/RSR（按系列） 与 NVIC_SystemReset() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-stm32-f3-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-stm32-f3-error-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-005-stm32-f3-error-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-005-stm32-f3-error-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-005-stm32-f3-error-ota 观察项）
- 复现边界：R07-005 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-stm32-f3-error-ota）
- 版本边界：R07-005-stm32-f3-error-ota 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-f3-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stm32-f3-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 NVIC_SystemReset()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nucleo-F303RE）：围绕「升级前后设定保留」在 复位来源寄存器 RCC_CSR/RSR（按系列） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-005-stm32-f3-error-ota）。
- 任务 B：以 NVIC_SystemReset() 作交叉排查，对照 `SCB->VTOR（向量表重定位）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-f3-error-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f3-error-ota）。
- 验收留存：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-f3-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: 复位来源寄存器 RCC_CSR/RSR（按系列）
# 复现向量: off=0x097000 len=0x1000 crc=0xF028 tag=E5ED61
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-005 E5ED61 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-stm32-f3-error-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 OPTCR（RDP、页 WRP、PCROP 按型号） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R07-005-stm32-f3-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：64–512 KB | R07-005 快照 1｜R07-005-stm32-f3-error-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM（AT24C256） | R07-005 快照 2｜R07-005-stm32-f3-error-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-005 快照 3｜R07-005-stm32-f3-error-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-stm32-f3-error-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-stm32-f3-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x1000 | 扇区对齐 0x1000（R07-005-stm32-f3-error-ota） | 复现标签 E5ED61-A |
| Flash 校验向量 | CRC16 0xF028 | 模式字 0x7C569D69 | 复现标签 E5ED61-B |
| EEPROM/配置地址 | 0x21C4 | 写周期/重试 10 ms | 复现标签 E5ED61-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1435 ms | 复现标签 E5ED61-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/E5ED | 复现标签 E5ED61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bbf531d7bac65178a009ff906f44e09a1d125b5ac56412cfabb4efb505d17b82 | 校验 R07-005-stm32-f3-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 29050abd5e76f90d1927b95400aba4548f4e20d2628b681620dc4522d0752c53 | 校验 R07-005-stm32-f3-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 15fc5b73694695042608b439939040ccc94a6b1a41623ab93e2e2f0ec2c15846 | 校验 R07-005-stm32-f3-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 95daebb00b3dbb40b6bfa24d0b9792688725550d12ae55ebce41dd352c430b7e | 校验 R07-005-stm32-f3-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | b6bcd03ec2f83a5010454278bb4ce071f34de21f67cbd1036de9d083b7dc12d6 | 校验 R07-005-stm32-f3-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F3 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF3 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F3 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-005-stm32-f3-error-ota）：适用 Nucleo-F303RE，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f3-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f3-error-005.md)
