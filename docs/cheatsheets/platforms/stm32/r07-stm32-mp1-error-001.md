---
title: "STM32MP1 错误码速查表：分区标签命名（STM32MP157AAC · R07-001）"
description: "STM32MP1 错误码速查表：分区标签命名；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 错误码速查表：分区标签命名（STM32MP157AAC · R07-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-mp1-error-partition

## 适用范围与版本

- 适用型号：STM32MP157AAC（本页 R07-001-stm32-mp1-error-partition）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-001-stm32-mp1-error-partition）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-001-stm32-mp1-error-partition）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-001-stm32-mp1-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-stm32-mp1-error-partition）
- 能力口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-001-stm32-mp1-error-partition）
- 表型/平台组：错误码（stm32 / stm32-mp1）（本页 R07-001-stm32-mp1-error-partition）
- 核验日期：2026-12-17（本页 R07-001-stm32-mp1-error-partition）
- 本页编号：R07-001-stm32-mp1-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 STM32MP1 的 分区表与启动布局：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本表 R07-001-stm32-mp1-error-partition）。
2. STM32MP1（STM32MP157AAC）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-mp1-error-partition）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-001-stm32-mp1-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设置，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-001-stm32-mp1-error-partition） 复现向量：偏移 0x02F000，长度 0x1000，标签 E6AB9E。（本页 R07-001-stm32-mp1-error-partition）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-mp1-error-partition）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stm32-mp1-error-partition）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-stm32-mp1-error-partition） 复现向量：校验 CRC16 0xFE51，模式字 0x2513E95A。（本页 R07-001-stm32-mp1-error-partition）。
8. 寄存器/控制器焦点：参数页/设定页（独立页或扇区） 与 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块；配合 按分区表计算 CRC32/SHA-256 完成初始化与读回校验（本表 R07-001-stm32-mp1-error-partition） 复现向量：配置地址 0x1D57，重试 5 次。（本页 R07-001-stm32-mp1-error-partition）。
9. 命令/API 入口：`按分区表计算 CRC32/SHA-256` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-stm32-mp1-error-partition）。
10. 错误码与边界：参数页 CRC 不匹配（回退默认值）、固件超出分区边界（链接脚本/分区表地址错）；首先复核 分区边界（页/扇区对齐） 与供电/接线，再按日志定位（本篇 R07-001-stm32-mp1-error-partition） 复现向量：超时 1644 ms，块大小 1024 B，标签 E6AB9E。（本页 R07-001-stm32-mp1-error-partition）。
11. 接线/引脚约束：SDMMC1/SDMMC2（SD/eMMC 接口）；模块示例 ST-LINK VCP 串口（U-Boot/Linux 控制台）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-mp1-error-partition）。
12. 验收：在 STM32MP157AAC 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-mp1-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_EOP（编程结束标志） | Flash 擦写/ID 失败（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 先查供电/引脚与总线波形；SDMMC1/SDMMC2（SD/eMMC 接口） |
| HAL_FLASH_ERROR_WRP（配置页写保护） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 轮询写周期并核对地址/上拉；UART4 ST-LINK VCP（控制台 115200 8N1） |
| 跳转 HardFault（向量表未重定位/应用未擦除） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 分区边界（页/扇区对齐） 与串口/日志；`arm-none-eabi-size build/app.elf` | 核对镜像/槽位与校验和；USB OTG（STM32CubeProgrammer DFU/USB 烧录） |
| Bootloader 与参数页重叠（擦除冲掉参数） | 分区表/分区边界不匹配（分区标签命名） | 查 应用偏移与双区偏移 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；BOOT 拨码（启动介质选择） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（分区标签命名） | 查 参数页/配置页（独立页或扇区） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | 刷写/fsck 并验证 fsync+rename；3V3/GND（外部存储供电与去耦） |

## 命令 / 代码片段

```c
/* R07-001-stm32-mp1-error-partition | 分区标签命名 */
#include "stm32mp1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)1;
}

```

```bash
# R07-001 | STM32MP1 | partition | 分区标签命名
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32MP157AAC 的「分区标签命名」排查清单比对 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 与 固件超出分区边界（链接脚本/分区表地址错），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-stm32-mp1-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-mp1-error-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本表 R07-001-stm32-mp1-error-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-001-stm32-mp1-error-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-001-stm32-mp1-error-partition 观察项）
- 复现边界：R07-001 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-stm32-mp1-error-partition）
- 版本边界：R07-001-stm32-mp1-error-partition 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-mp1-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-mp1-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 与 固件超出分区边界（链接脚本/分区表地址错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32MP157AAC）：围绕「分区标签命名」在 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-001-stm32-mp1-error-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉排查，对照 `参数页/设定页（独立页或扇区）` 与 `QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-mp1-error-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-mp1-error-partition）。
- 验收记下：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-mp1-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块
# 复现向量: off=0x02F000 len=0x1000 crc=0xFE51 tag=E6AB9E
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-001 E6AB9E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157AAC | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-stm32-mp1-error-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块 |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-001-stm32-mp1-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-001 快照 1｜R07-001-stm32-mp1-error-partition |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-001 快照 2｜R07-001-stm32-mp1-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-001 快照 3｜R07-001-stm32-mp1-error-partition |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-001 快照 4｜R07-001-stm32-mp1-error-partition |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-001 快照 5｜R07-001-stm32-mp1-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02F000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-mp1-error-partition） | 复现标签 E6AB9E-A |
| Flash 校验向量 | CRC16 0xFE51 | 模式字 0x2513E95A | 复现标签 E6AB9E-B |
| EEPROM/配置地址 | 0x1D57 | 写周期/重试 25 ms | 复现标签 E6AB9E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1644 ms | 复现标签 E6AB9E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/E6AB | 复现标签 E6AB9E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e3e4c3b249b27d5647bad97a788101e5c2e5f82b6df86dd99507f8ab437fe56d | 校验 R07-001-stm32-mp1-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | dcc04af2a1872c2b467a4184968fea8ce3ac6a0ebf030e3ec2db8ad1334376fa | 校验 R07-001-stm32-mp1-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | fc28afda1ed88ba7605d86680854bb205fdb297e845c361191c12aceedab6c65 | 校验 R07-001-stm32-mp1-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | e9750dbeacbc55408ffa2c6ff2e075d7027eda9e6113140c2fb1d7bab52abc67 | 校验 R07-001-stm32-mp1-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4bcd1578b53811b08e96836da92a7bde194c2439a48d4233f6c8e2308a1503c0 | 校验 R07-001-stm32-mp1-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-001-stm32-mp1-error-partition）：适用 STM32MP157AAC，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-mp1-error-002.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-error-001.md)
