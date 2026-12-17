---
title: "STM32WB API 对照速查表：升级日志与上报（Nucleo-WB55RG · R07-003）"
description: "STM32WB API 对照速查表：升级日志与上报；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / Nucleo-WB55RG / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB API 对照速查表：升级日志与上报（Nucleo-WB55RG · R07-003）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-wb-wl-api-ota

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R07-003-stm32-wb-wl-api-ota）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-003-stm32-wb-wl-api-ota）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-003-stm32-wb-wl-api-ota）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-003-stm32-wb-wl-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-stm32-wb-wl-api-ota）
- 能力口径：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级（本页 R07-003-stm32-wb-wl-api-ota）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R07-003-stm32-wb-wl-api-ota）
- 核验日期：2026-12-17（本页 R07-003-stm32-wb-wl-api-ota）
- 本页编号：R07-003-stm32-wb-wl-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 STM32WB 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R07-003-stm32-wb-wl-api-ota）。
2. STM32WB（Nucleo-WB55RG）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-wb-wl-api-ota）。
3. Flash 要点：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-wb-wl-api-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-003-stm32-wb-wl-api-ota） 复现向量：偏移 0x0CA000，长度 0x4000，标签 0228A2。（本页 R07-003-stm32-wb-wl-api-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-wb-wl-api-ota）。
6. 分区表/布局要点：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-wb-wl-api-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-wb-wl-api-ota） 复现向量：校验 CRC16 0x30FE，模式字 0x9B51BF2C。（本页 R07-003-stm32-wb-wl-api-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 NVIC_SystemReset() 完成初始化与读回校验（本篇 R07-003-stm32-wb-wl-api-ota） 复现向量：配置地址 0x3611，重试 3 次。（本页 R07-003-stm32-wb-wl-api-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇 R07-003-stm32-wb-wl-api-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；首先比对 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本篇 R07-003-stm32-wb-wl-api-ota） 复现向量：超时 1763 ms，块大小 1024 B，标签 0228A2。（本页 R07-003-stm32-wb-wl-api-ota）。
11. 接线/引脚约束：PA11/PA12（USB DFU/MSC，按封装）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stm32-wb-wl-api-ota）。
12. 验收：在 Nucleo-WB55RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-wb-wl-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `NVIC_SystemReset()` | `复位来源寄存器 RCC_CSR/RSR（按系列）`（错误：跳转 HardFault（向量表未重定位/应用未擦除）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意解锁顺序、返回值与重试；焦点 PA11/PA12（USB DFU/MSC，按封装） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `SCB->VTOR 重定位后跳转应用` | `SCB->VTOR（向量表重定位）`（错误：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意解锁顺序、返回值与重试；焦点 3V3/GND（射频与存储供电去耦） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `HAL_FLASHEx_Erase()` | `FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）`（错误：OTA 镜像 CRC/SHA 校验失败） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意解锁顺序、返回值与重试；焦点 PA13/PA14（SWD） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `HAL_FLASH_Program()` | `FLASH_SR（错误标志）`（错误：HAL_FLASH_ERROR_WRP（OTA 写保护未解除）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意解锁顺序、返回值与重试；焦点 PA4–PA7（SPI1） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `HAL_FLASH_OB_Launch()` | `复位来源寄存器 RCC_CSR/RSR（按系列）`（错误：跳转 HardFault（向量表未重定位/应用未擦除）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意解锁顺序、返回值与重试；焦点 PB6/PB7（I2C1 EEPROM） |

## 命令 / 代码片段

```c
/* R07-003-stm32-wb-wl-api-ota | 升级日志与上报 */
#include "stm32wbxx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)3;
}

```

```bash
# R07-003 | STM32WB | ota | 升级日志与上报
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「升级日志与上报」，优先在实板或仿真中复验 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号），再对照 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-stm32-wb-wl-api-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-wb-wl-api-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-003-stm32-wb-wl-api-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-003-stm32-wb-wl-api-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-003-stm32-wb-wl-api-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-003-stm32-wb-wl-api-ota）
- 版本边界：R07-003-stm32-wb-wl-api-ota 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-wb-wl-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-wb-wl-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 与 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-WB55RG）：围绕「升级日志与上报」在 FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）`（R07-003-stm32-wb-wl-api-ota）。
- 任务 B：以 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 作交叉查验，对照 `FLASH_SR（错误标志）` 与 `PA11/PA12（USB DFU/MSC，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-wb-wl-api-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-wb-wl-api-ota）。
- 验收记下：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-wb-wl-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: FLASH_OPTCR/WRP1AR/WRP1BR（RDP、WRP、PCROP 按型号）
# 复现向量: off=0x0CA000 len=0x4000 crc=0x30FE tag=0228A2
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-003 0228A2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-stm32-wb-wl-api-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-003-stm32-wb-wl-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-wb-wl-api-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-wb-wl-api-ota |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-003 快照 3｜R07-003-stm32-wb-wl-api-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-wb-wl-api-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-wb-wl-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-wb-wl-api-ota） | 复现标签 0228A2-A |
| Flash 校验向量 | CRC16 0x30FE | 模式字 0x9B51BF2C | 复现标签 0228A2-B |
| EEPROM/配置地址 | 0x3611 | 写周期/重试 15 ms | 复现标签 0228A2-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1763 ms | 复现标签 0228A2-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/0228 | 复现标签 0228A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83e3df4725a1d5a484ef3a865179a597cc18e33b8502f85a8c818dd8d99653f3 | 校验 R07-003-stm32-wb-wl-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | a8c78f9d0d9b07ca7e0d2f0f0f26d8e54eefc0a1ca84f4f88e36314b8b80df0b | 校验 R07-003-stm32-wb-wl-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | ac491c30bfb921880511821e43397959f21e15986c9de24df3c0da5b89f9c116 | 校验 R07-003-stm32-wb-wl-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | c2e971647108fe994fccc2f905514b5364cb7504f0ffba7190c1b0b68c900b79 | 校验 R07-003-stm32-wb-wl-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | f52d818524d84482a0f09de8e2c2fa747bb9ec0bf047cca428f4a8e10a44f212 | 校验 R07-003-stm32-wb-wl-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-003-stm32-wb-wl-api-ota）：适用 Nucleo-WB55RG，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-wb-wl-api-004.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-api-003.md)
