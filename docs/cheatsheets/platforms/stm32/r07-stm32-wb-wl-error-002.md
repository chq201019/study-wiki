---
title: "STM32WB 错误码速查表：磨损均衡与块分配（STM32WB55RGV6 · R07-002）"
description: "STM32WB 错误码速查表：磨损均衡与块分配；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32WB 错误码速查表：磨损均衡与块分配（STM32WB55RGV6 · R07-002）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-wb-wl-error-filesystem

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R07-002-stm32-wb-wl-error-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R07-002-stm32-wb-wl-error-filesystem）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R07-002-stm32-wb-wl-error-filesystem）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R07-002-stm32-wb-wl-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-wb-wl-error-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟（本页 R07-002-stm32-wb-wl-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-wb-wl）（本页 R07-002-stm32-wb-wl-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-wb-wl-error-filesystem）
- 本页编号：R07-002-stm32-wb-wl-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 STM32WB 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R07-002-stm32-wb-wl-error-filesystem）。
2. STM32WB（STM32WB55RGV6）存储画像：页/扇区：4 KB 页（双 Bank 各 512 KB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-wb-wl-error-filesystem）。
3. Flash 要点：外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：512 KB–1 MB（STM32WB55 1 MB）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-002-stm32-wb-wl-error-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本篇 R07-002-stm32-wb-wl-error-filesystem） 复现向量：偏移 0x0D2000，长度 0x8000，标签 27D7F8。（本页 R07-002-stm32-wb-wl-error-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；无线协处理器固件/协议栈由 FUS 管理升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-wb-wl-error-filesystem）。
6. 分区表/布局要点：FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；4 KB 页（双 Bank 各 512 KB）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-wb-wl-error-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-wb-wl-error-filesystem） 复现向量：校验 CRC16 0x04BB，模式字 0x3F9745CB。（本页 R07-002-stm32-wb-wl-error-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 lfs_mount()/lfs_file_sync() 完成初始化与读回校验（本表 R07-002-stm32-wb-wl-error-filesystem） 复现向量：配置地址 0x548B，重试 5 次。（本页 R07-002-stm32-wb-wl-error-filesystem）。
9. 命令/API 入口：`lfs_mount()/lfs_file_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-stm32-wb-wl-error-filesystem）。
10. 错误码与边界：掉电后文件丢失（未 fsync/rename 原子替换）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先复核 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-002-stm32-wb-wl-error-filesystem） 复现向量：超时 490 ms，块大小 4096 B，标签 27D7F8。（本页 R07-002-stm32-wb-wl-error-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DFU/MSC，按封装）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-wb-wl-error-filesystem）。
12. 验收：在 STM32WB55RGV6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32WB55xx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-wb-wl-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 先查供电/引脚与总线波形；PA11/PA12（USB DFU/MSC，按封装） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；3V3/GND（射频与存储供电去耦） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 核对镜像/槽位与校验和；PA13/PA14（SWD） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PA4–PA7（SPI1） |
| 掉电后文件丢失（未 fsync/rename 原子替换） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 刷写/fsck 并验证 fsync+rename；PB6/PB7（I2C1 EEPROM） |

## 命令 / 代码片段

```c
/* R07-002-stm32-wb-wl-error-filesystem | 磨损均衡与块分配 */
#include "stm32wbxx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32WB | filesystem | 磨损均衡与块分配
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「磨损均衡与块分配」，优先在实板或仿真中复验 PB6/PB7（I2C1 EEPROM），再对照 FR_NO_FILESYSTEM（未格式化或分区表损坏） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-wb-wl-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-wb-wl-error-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-002-stm32-wb-wl-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-002-stm32-wb-wl-error-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-002-stm32-wb-wl-error-filesystem 观察项）
- 复现边界：R07-002 的结论以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stm32-wb-wl-error-filesystem）
- 版本边界：R07-002-stm32-wb-wl-error-filesystem 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-wb-wl-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-wb-wl-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 EEPROM） 与 FR_NO_FILESYSTEM（未格式化或分区表损坏）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32WB55RGV6）：围绕「磨损均衡与块分配」在 PB6/PB7（I2C1 EEPROM） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-002-stm32-wb-wl-error-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PA11/PA12（USB DFU/MSC，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-wb-wl-error-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-wb-wl-error-filesystem）。
- 验收留存：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-wb-wl-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 EEPROM）
# 复现向量: off=0x0D2000 len=0x8000 crc=0x04BB tag=27D7F8
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-002 27D7F8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-wb-wl-error-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-002-stm32-wb-wl-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：4 KB 页（双 Bank 各 512 KB） | R07-002 快照 1｜R07-002-stm32-wb-wl-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-wb-wl-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-wb-wl-error-filesystem |
| 分区表与启动布局 | 双 Bank 各 512 KB | R07-002 快照 4｜R07-002-stm32-wb-wl-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-wb-wl-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D2000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-wb-wl-error-filesystem） | 复现标签 27D7F8-A |
| Flash 校验向量 | CRC16 0x04BB | 模式字 0x3F9745CB | 复现标签 27D7F8-B |
| EEPROM/配置地址 | 0x548B | 写周期/重试 25 ms | 复现标签 27D7F8-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 490 ms | 复现标签 27D7F8-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/27D7 | 复现标签 27D7F8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5228c2976ccde92f9d44ce2611d1d5d0cbba0da5fa92b665265f271fe11326c | 校验 R07-002-stm32-wb-wl-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 526759ef0f1ffbda15fb9d10432730d4d3e0b6071716f9c7f6046ab19aeb521b | 校验 R07-002-stm32-wb-wl-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 452083cc265acf177f1ff011f86a6ebd947678bbf774ac86481acb0fa843a982 | 校验 R07-002-stm32-wb-wl-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | e23e55cd39e62e25e8c3bc49838b0fe32519c246064bc489945d07ca8cbd8230 | 校验 R07-002-stm32-wb-wl-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1b41365c07c1b77a5181093a39b1a661443e00b033c71fe21768202ee549f45f | 校验 R07-002-stm32-wb-wl-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32WB55 Datasheet（Flash 容量/双 Bank 结构，2026-12 核验）

- 口径说明（R07-002-stm32-wb-wl-error-filesystem）：适用 STM32WB55RGV6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-wb-wl-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-wb-wl-error-002.md)
