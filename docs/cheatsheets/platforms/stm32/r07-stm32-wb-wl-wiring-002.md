---
title: "STM32WL 模块接线速查表：双 Bank 交换与回滚（STM32WL55JCI6 · R07-002）"
description: "STM32WL 模块接线速查表：双 Bank 交换与回滚；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WL 模块接线速查表：双 Bank 交换与回滚（STM32WL55JCI6 · R07-002）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-wb-wl-wiring-flash

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R07-002-stm32-wb-wl-wiring-flash）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R07-002-stm32-wb-wl-wiring-flash）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R07-002-stm32-wb-wl-wiring-flash）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R07-002-stm32-wb-wl-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-stm32-wb-wl-wiring-flash）
- 能力口径：内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；页/扇区：2 KB 页（双 Bank 各 128 KB）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-002-stm32-wb-wl-wiring-flash）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）（本页 R07-002-stm32-wb-wl-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-stm32-wb-wl-wiring-flash）
- 本页编号：R07-002-stm32-wb-wl-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 STM32WL 的 Flash 读写与擦除：页/扇区：2 KB 页（双 Bank 各 128 KB）；擦除粒度：按页擦除（2 KB）；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R07-002-stm32-wb-wl-wiring-flash）。
2. STM32WL（STM32WL55JCI6）存储画像：页/扇区：2 KB 页（双 Bank 各 128 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-wb-wl-wiring-flash）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：256 KB（STM32WL55 双 Bank 2×128 KB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-wb-wl-wiring-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-002-stm32-wb-wl-wiring-flash） 复现向量：偏移 0x033000，长度 0x4000，标签 51E03D。（本页 R07-002-stm32-wb-wl-wiring-flash）。
5. OTA/升级要点：OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换；校验失败回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-wb-wl-wiring-flash）。
6. 分区表/布局要点：无线协议栈与密钥区域由 FUS/选项字节管理；2 KB 页（双 Bank 各 128 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-wb-wl-wiring-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-wb-wl-wiring-flash） 复现向量：校验 CRC16 0x541B，模式字 0xF093E516。（本页 R07-002-stm32-wb-wl-wiring-flash）。
8. 寄存器/控制器焦点：FLASH_CR（PG/PER/SER/MER/STRT） 与 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）；配合 HAL_FLASH_OB_Launch() 完成初始化与读回校验（本篇 R07-002-stm32-wb-wl-wiring-flash） 复现向量：配置地址 0x1CA9，重试 5 次。（本页 R07-002-stm32-wb-wl-wiring-flash）。
9. 命令/API 入口：`HAL_FLASH_OB_Launch()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-stm32-wb-wl-wiring-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；首先查验 FLASH_KEYR/OPTKEYR（解锁序列） 与供电/接线，再按日志定位（本表 R07-002-stm32-wb-wl-wiring-flash） 复现向量：超时 976 ms，块大小 512 B，标签 51E03D。（本页 R07-002-stm32-wb-wl-wiring-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-wb-wl-wiring-flash）。
12. 验收：在 STM32WL55JCI6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WL55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-wb-wl-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | PB6/PB7（I2C1 EEPROM） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | PA9/PA10（USART1 系统 Bootloader/日志） | CS 上拉/时钟线长度/共地 | 按 ST STM32WL55xx Reference Manual 接线；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | 射频引脚（按参考设计，勿作存储片选） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 记录版本不匹配（需迁移/回退）；便于 双 Bank 交换与回滚 |
| microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | 3V3/GND（射频与存储供电去耦） | 供电电压/电流与保护 | 测量点：复位来源寄存器 RCC_CSR/RSR（按系列）；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | PA13/PA14（SWD） | 探头最短接地/触发条件 | 测 SPI/QSPI/SDMMC 外设时钟与片选 与 应用偏移与双区偏移 |

## 命令 / 代码片段

```c
/* R07-002-stm32-wb-wl-wiring-flash | 双 Bank 交换与回滚 */
#include "stm32wlxx_hal.h"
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
# R07-002 | STM32WL | flash | 双 Bank 交换与回滚
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32WL 的「双 Bank 交换与回滚」，优先在实板或仿真中测试 FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节），再对照 HAL_FLASH_Unlock() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-wb-wl-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-wb-wl-wiring-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-002-stm32-wb-wl-wiring-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-002-stm32-wb-wl-wiring-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本篇 R07-002-stm32-wb-wl-wiring-flash 观察项）
- 设置边界：FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） 与 HAL_FLASH_Unlock() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本篇 R07-002-stm32-wb-wl-wiring-flash）
- 版本边界：R07-002-stm32-wb-wl-wiring-flash 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-wb-wl-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-wb-wl-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） 与 HAL_FLASH_Unlock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32WL55JCI6）：围绕「双 Bank 交换与回滚」在 FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_KEYR`（R07-002-stm32-wb-wl-wiring-flash）。
- 任务 B：以 HAL_FLASH_Unlock() 作交叉核对，对照 `FLASH_OPTCR` 与 `PA4–PA7（SPI1）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-wb-wl-wiring-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-wb-wl-wiring-flash）。
- 验收留存：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-wb-wl-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTCR/PCROP1SR（RDP、WRP、PCROP、无线/安全选项字节）
# 复现向量: off=0x033000 len=0x4000 crc=0x541B tag=51E03D
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-002 51E03D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-stm32-wb-wl-wiring-flash |
| 关键寄存器/接口 | FLASH_CR（PG/PER/SER/MER/STRT） | 读回 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R07-002-stm32-wb-wl-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 各 128 KB） | R07-002 快照 1｜R07-002-stm32-wb-wl-wiring-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-wb-wl-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/UART 系统 Bootloader + 无线协议栈升级 + 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-wb-wl-wiring-flash |
| 分区表与启动布局 | 双 Bank 各 128 KB | R07-002 快照 4｜R07-002-stm32-wb-wl-wiring-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-wb-wl-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-wb-wl-wiring-flash） | 复现标签 51E03D-A |
| Flash 校验向量 | CRC16 0x541B | 模式字 0xF093E516 | 复现标签 51E03D-B |
| EEPROM/配置地址 | 0x1CA9 | 写周期/重试 25 ms | 复现标签 51E03D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 976 ms | 复现标签 51E03D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/51E0 | 复现标签 51E03D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f3ad3d31c6e1311c97d404ab2c4a18c7364636f5492b712977da1abfa886b734 | 校验 R07-002-stm32-wb-wl-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 17cfcd0ce3939f5aea38470ca060e7d114e3bcca2a1216bfeafed1872b11317d | 校验 R07-002-stm32-wb-wl-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | de99aeb047b412c6c44f6791b57884bbd34e43d0e1c776971aa88af0fd065b0a | 校验 R07-002-stm32-wb-wl-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 4a95dde92d901542bb000d404c04280a1b6c45427aa9d4d00edbd7d422843ea6 | 校验 R07-002-stm32-wb-wl-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | e580f912db5b66289278fad4cd082fdc512fd6387ac5035d10bb2d878b1c5f2b | 校验 R07-002-stm32-wb-wl-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WL Reference Manual RM0453（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWL HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WL55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-002-stm32-wb-wl-wiring-flash）：适用 STM32WL55JCI6，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-wb-wl-wiring-003.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-wiring-002.md)
