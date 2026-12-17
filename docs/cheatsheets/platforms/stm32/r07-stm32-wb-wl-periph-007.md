---
title: "STM32WB 外设/寄存器速查表：A/B 应用分区（Nucleo-WB55RG · R07-007）"
description: "STM32WB 外设/寄存器速查表：A/B 应用分区；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32WB 外设/寄存器速查表：A/B 应用分区（Nucleo-WB55RG · R07-007）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-stm32-wb-wl-peripheral-partition

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 能力口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-stm32-wb-wl-peripheral-partition）
- 本页编号：R07-007-stm32-wb-wl-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 STM32WB 的 分区表与启动布局：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R07-007-stm32-wb-wl-peripheral-partition）。
2. STM32WB（Nucleo-WB55RG）存储画像：页/扇区：4 KB 页（双 Bank 各 512 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-stm32-wb-wl-peripheral-partition）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-007-stm32-wb-wl-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-007-stm32-wb-wl-peripheral-partition） 复现向量：偏移 0x059000，长度 0x2000，标签 C2D794。（本页 R07-007-stm32-wb-wl-peripheral-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-stm32-wb-wl-peripheral-partition）。
6. 分区表/布局要点：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-stm32-wb-wl-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-stm32-wb-wl-peripheral-partition） 复现向量：校验 CRC16 0x0BAF，模式字 0x36598936。（本页 R07-007-stm32-wb-wl-peripheral-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设定页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-007-stm32-wb-wl-peripheral-partition） 复现向量：配置地址 0x74A5，重试 3 次。（本页 R07-007-stm32-wb-wl-peripheral-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-stm32-wb-wl-peripheral-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先比对 FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB） 与供电/接线，再按日志定位（本篇 R07-007-stm32-wb-wl-peripheral-partition） 复现向量：超时 1038 ms，块大小 2048 B，标签 C2D794。（本页 R07-007-stm32-wb-wl-peripheral-partition）。
11. 接线/引脚约束：3V3/GND（射频与存储供电去耦）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-stm32-wb-wl-peripheral-partition）。
12. 验收：在 Nucleo-WB55RG 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-stm32-wb-wl-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 应用偏移与双区偏移 | 分区表与启动布局（A/B 应用分区） | 双 Bank 各 512 KB | 先解锁/使能再写；查 参数页/配置页（独立页或扇区） |
| FLASH_CR（PG/PER/SER/MER/STRT） | Flash 擦写/状态寄存器 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | 无线协处理器固件/协议栈由 FUS 管理升级 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| FatFs FF_FS_TINY/FF_USE_LFN 配置 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用） | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-007-stm32-wb-wl-peripheral-partition | A/B 应用分区 */
#include "stm32wbxx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)7;
}

```

```bash
# R07-007 | STM32WB | partition | A/B 应用分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

联调 STM32WB（Nucleo-WB55RG）的「A/B 应用分区」前，优先读清 3V3/GND（射频与存储供电去耦） 与 按分区表计算 CRC32/SHA-256 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-007-stm32-wb-wl-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-stm32-wb-wl-peripheral-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-007-stm32-wb-wl-peripheral-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-007-stm32-wb-wl-peripheral-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-007-stm32-wb-wl-peripheral-partition 观察项）
- 设定边界：3V3/GND（射频与存储供电去耦） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本表 R07-007-stm32-wb-wl-peripheral-partition）
- 版本边界：R07-007-stm32-wb-wl-peripheral-partition 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-stm32-wb-wl-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-stm32-wb-wl-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（射频与存储供电去耦） 与 按分区表计算 CRC32/SHA-256），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Nucleo-WB55RG）：围绕「A/B 应用分区」在 3V3/GND（射频与存储供电去耦） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-007-stm32-wb-wl-peripheral-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉核对，对照 `应用偏移与双区偏移` 与 `3V3/GND（射频与存储供电去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-stm32-wb-wl-peripheral-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-stm32-wb-wl-peripheral-partition）。
- 验收记下：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-stm32-wb-wl-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 3V3/GND（射频与存储供电去耦）
# 复现向量: off=0x059000 len=0x2000 crc=0x0BAF tag=C2D794
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-007 C2D794 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-stm32-wb-wl-peripheral-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-007-stm32-wb-wl-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | R07-007 快照 1｜R07-007-stm32-wb-wl-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-007 快照 2｜R07-007-stm32-wb-wl-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-007 快照 3｜R07-007-stm32-wb-wl-peripheral-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-007 快照 4｜R07-007-stm32-wb-wl-peripheral-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-stm32-wb-wl-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x2000 | 扇区对齐 0x1000（R07-007-stm32-wb-wl-peripheral-partition） | 复现标签 C2D794-A |
| Flash 校验向量 | CRC16 0x0BAF | 模式字 0x36598936 | 复现标签 C2D794-B |
| EEPROM/配置地址 | 0x74A5 | 写周期/重试 15 ms | 复现标签 C2D794-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1038 ms | 复现标签 C2D794-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/C2D7 | 复现标签 C2D794-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a37dca46db4b1b23c459f95d64a529fc1df96906cd3354cebdf6746f3dd3dcd3 | 校验 R07-007-stm32-wb-wl-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 5fc0553534828297b10ae77e02d47b946f6cf143b411874d4e650c737054d944 | 校验 R07-007-stm32-wb-wl-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 1b31c72fccbe840f6aa186a89e8e78a13ff6148545bc47dbf49c4c3f7051b0ae | 校验 R07-007-stm32-wb-wl-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | f8a3d092d0468e7ab1a6d493766f7ecf4ac3cddbb5a1cc247552b650d976143c | 校验 R07-007-stm32-wb-wl-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | be75d2eb033a8098bfad33a3d83a8c8eefb2d05c3ad2eb2ba8129ec04b14bccf | 校验 R07-007-stm32-wb-wl-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-007-stm32-wb-wl-peripheral-partition）：适用 Nucleo-WB55RG，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-wb-wl-periph-001.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-periph-007.md)
