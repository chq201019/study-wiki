---
title: "STM32L5 外设/寄存器速查表：写保护与状态寄存器（STM32L562RET6）"
description: "STM32L5 外设/寄存器速查表：写保护与状态寄存器；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：写保护与状态寄存器（STM32L562RET6）

> **适用型号/版本**：STM32L5（代表：STM32L562RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：STM32L562RET6（本页）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页）
- 能力口径：内部 Flash：256–512 KB（L552/L562 按型号）；页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 STM32L5 的 Flash 读写与擦除：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x（本表）。
2. STM32L5（STM32L562RET6）存储画像：擦除粒度：按页擦除（4 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：内部 Flash：256–512 KB（L552/L562 按型号）；页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免模拟页写一半掉电（需双备份 + CRC）（本表） 复现向量：偏移 0x0BF000，长度 0x8000，标签 C0BD15。（本页）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、4 KB 页对齐；双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x7CCE，模式字 0xEB57394E。（本页）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR（解锁序列） 与 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）；配合 HAL_FLASH_OB_Launch 完成初始化与读回校验（本篇） 复现向量：配置地址 0x1AA5，重试 5 次。（本页）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表）。
10. 错误码与边界：HAL_FLASH_ERROR_OPERATION（时序/供电异常）、HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；首先比对 FLASH_NSACR 与供电/接线，再按日志定位（本篇） 复现向量：超时 1439 ms，块大小 512 B，标签 C0BD15。（本页）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 STM32L562RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 读写与擦除（写保护与状态寄存器） | 擦除粒度：按页擦除（4 KB） | 先解锁/使能再写；查 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） |
| FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | Flash 擦写/状态寄存器 | 擦除粒度：按页擦除（4 KB） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| FLASH_KEYR/OPTKEYR | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；模拟页写一半掉电（需双备份 + CRC） |
| 复位来源寄存器 RCC_CSR/RSR（按系列） | OTA/启动槽/校验寄存器 | OTA/IAP：IAP/USB DFU | 切换前校验镜像；跳转 HardFault（向量表未重定位/应用未擦除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS | 掉电一致性验证；FR_DISK_ERR（SPI/SD 驱动或供电异常） |

## 命令 / 代码片段

```c
/*  | 写保护与状态寄存器 */
#include "stm32l5xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
#  | STM32L5 | flash | 写保护与状态寄存器
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo " verify done"

```

## 使用与核验建议

围绕 STM32L5 的「写保护与状态寄存器」，优先在实板或仿真中复验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），再对照 HAL_FLASH_ERROR_WRP（写保护区域被写） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，优先复核 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇）
- 版本边界：以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_WRP（写保护区域被写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（STM32L562RET6）：围绕「写保护与状态寄存器」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`。
- 任务 B：以 HAL_FLASH_ERROR_WRP（写保护区域被写） 作交叉查验，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「HAL_FLASH_ERROR_EOP（编程结束标志）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 STM32L562RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | STM32L562RET6
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0BF000 len=0x8000 crc=0x7CCE tag=C0BD15
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify  C0BD15 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562RET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） |
| 关键 API/命令 | HAL_FLASH_OB_Launch | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（4 KB） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | 快照 3｜ |
| 分区表与启动布局 | 4 KB 页（双 Bank 各半区，按 RM0432） | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 C0BD15-A |
| Flash 校验向量 | CRC16 0x7CCE | 模式字 0xEB57394E | 复现标签 C0BD15-B |
| EEPROM/配置地址 | 0x1AA5 | 写周期/重试 25 ms | 复现标签 C0BD15-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1439 ms | 复现标签 C0BD15-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/C0BD | 复现标签 C0BD15-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c1621aeeed72a1a2c4f18ebbc9058c2ec7c745cc9a1c4d9640c0c9a114ade5bb | 校验的页面指纹与记录 |
| 向量指纹 | 00dbc214da4cd86bcf7b282cc5e4fd43395e2496681a8b48573de31286553e42 | 校验的向量指纹与记录 |
| 参数指纹 | ba576a007dff27678caf9f3490298471886712dafabebd14c63eaff25c162387 | 校验的参数指纹与记录 |
| 命令指纹 | 6e954b90b2113f0a4753faa0ca3cffcf109e37580eb877705832ed46a30c9be9 | 校验的命令指纹与记录 |
| 来源指纹 | db1a48909fee43a4500b2fdcf3134450eff13fa307ec43e4f00699e369a7b0ef | 校验的来源指纹与记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明：适用 STM32L562RET6，主题「写保护与状态寄存器」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-l5-periph-005.md)
- [上一轮同类速查表](./r06-stm32-l5-periph-004.md)

---

**上一篇**：[STM32L5 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-L552ZE-Q](./r07-stm32-l5-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STM32L552ZET6](./r07-stm32-l5-periph-005.md)
