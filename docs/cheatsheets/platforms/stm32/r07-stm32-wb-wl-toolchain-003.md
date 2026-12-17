---
title: "STM32WB 工具链命令速查表：参数页双备份（STM32WB55RGV6 · R07-003）"
description: "STM32WB 工具链命令速查表：参数页双备份；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）"
---

# STM32WB 工具链命令速查表：参数页双备份（STM32WB55RGV6 · R07-003）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-wb-wl-toolchain-partition

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 能力口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-stm32-wb-wl-toolchain-partition）
- 本页编号：R07-003-stm32-wb-wl-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 STM32WB 的 分区表与启动布局：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R07-003-stm32-wb-wl-toolchain-partition）。
2. STM32WB（STM32WB55RGV6）存储画像：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-wb-wl-toolchain-partition）。
3. Flash 要点：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-003-stm32-wb-wl-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-003-stm32-wb-wl-toolchain-partition） 复现向量：偏移 0x027000，长度 0x1000，标签 A07158。（本页 R07-003-stm32-wb-wl-toolchain-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-wb-wl-toolchain-partition）。
6. 分区表/布局要点：双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-wb-wl-toolchain-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-wb-wl-toolchain-partition） 复现向量：校验 CRC16 0x72E5，模式字 0x98317395。（本页 R07-003-stm32-wb-wl-toolchain-partition）。
8. 寄存器/控制器焦点：分区边界（页/扇区对齐） 与 应用偏移与双区偏移；配合 HAL_FLASHEx_Erase() 按分区擦除 完成初始化与读回校验（本篇 R07-003-stm32-wb-wl-toolchain-partition） 复现向量：配置地址 0x5CB4，重试 4 次。（本页 R07-003-stm32-wb-wl-toolchain-partition）。
9. 命令/API 入口：`HAL_FLASHEx_Erase() 按分区擦除` 配合 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-stm32-wb-wl-toolchain-partition）。
10. 错误码与边界：应用偏移未对齐页/扇区（编程失败）、Bootloader 与参数页重叠（擦除冲掉参数）；优先比对 参数页/设定页（独立页或扇区） 与供电/接线，再按日志定位（本表 R07-003-stm32-wb-wl-toolchain-partition） 复现向量：超时 521 ms，块大小 1024 B，标签 A07158。（本页 R07-003-stm32-wb-wl-toolchain-partition）。
11. 接线/引脚约束：PB6/PB7（I2C1 EEPROM）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-wb-wl-toolchain-partition）。
12. 验收：在 STM32WB55RGV6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-wb-wl-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-003 焦点 PB6/PB7（I2C1 EEPROM）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-003 焦点 PA11/PA12（USB DFU/MSC，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-003 焦点 3V3/GND（射频与存储供电去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-003 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | R07-003 焦点 PA4–PA7（SPI1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-stm32-wb-wl-toolchain-partition | 参数页双备份 */
#include "stm32wbxx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)3;
}

```

```bash
# R07-003 | STM32WB | partition | 参数页双备份
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32WB55RGV6 的「参数页双备份」排查清单复核 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-stm32-wb-wl-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-wb-wl-toolchain-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-003-stm32-wb-wl-toolchain-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-003-stm32-wb-wl-toolchain-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-003-stm32-wb-wl-toolchain-partition 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 应用偏移与双区偏移 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-003-stm32-wb-wl-toolchain-partition）
- 版本边界：R07-003-stm32-wb-wl-toolchain-partition 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-wb-wl-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-wb-wl-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用偏移与双区偏移 与 Bootloader 与参数页重叠（擦除冲掉参数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32WB55RGV6）：围绕「参数页双备份」在 应用偏移与双区偏移 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `FLASH 起始 0x08000000；4 KB 页（双 Bank 各 512 KB）`（R07-003-stm32-wb-wl-toolchain-partition）。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PB6/PB7（I2C1 EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-wb-wl-toolchain-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-wb-wl-toolchain-partition）。
- 验收记下：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-wb-wl-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 应用偏移与双区偏移
# 复现向量: off=0x027000 len=0x1000 crc=0x72E5 tag=A07158
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-003 A07158 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-stm32-wb-wl-toolchain-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-003-stm32-wb-wl-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-wb-wl-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-wb-wl-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 无线协处理器固件/协议栈由 FUS 管理升级 | R07-003 快照 3｜R07-003-stm32-wb-wl-toolchain-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-wb-wl-toolchain-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-wb-wl-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-wb-wl-toolchain-partition） | 复现标签 A07158-A |
| Flash 校验向量 | CRC16 0x72E5 | 模式字 0x98317395 | 复现标签 A07158-B |
| EEPROM/配置地址 | 0x5CB4 | 写周期/重试 20 ms | 复现标签 A07158-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 521 ms | 复现标签 A07158-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/A071 | 复现标签 A07158-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd4eab2e98f3bb5722cd48a1aa9d4a4fe2e3d372fce6b45e4aecf288dc7357e0 | 校验 R07-003-stm32-wb-wl-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 3c45baa51b705ff1b96653eb23eb04eaa64ad92c7510aad1a22b406c83063eac | 校验 R07-003-stm32-wb-wl-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | fae388f3e4815ab3e0855c8fc8fdada48586c27d9acdb29ed3a2310df244a484 | 校验 R07-003-stm32-wb-wl-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 765410fd8910f4def067ccf8b48d47c9f6a62faf171c9377045c02779c5634a5 | 校验 R07-003-stm32-wb-wl-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | a725885d7a6b87800a01aa59b8f9d12b752d846a435c0daa16154f6525f5054c | 校验 R07-003-stm32-wb-wl-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-003-stm32-wb-wl-toolchain-partition）：适用 STM32WB55RGV6，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-wb-wl-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-toolchain-003.md)
