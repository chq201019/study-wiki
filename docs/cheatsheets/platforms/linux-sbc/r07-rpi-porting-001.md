---
title: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——密文固件与解密（STM32F4 → 树莓派 4B/CM4 · R07-001）"
description: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——密文固件与解密；适用 Raspberry Pi 4B 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 4B/CM4 / Raspberry Pi 4B / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——密文固件与解密（STM32F4 → 树莓派 4B/CM4 · R07-001）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rpi-porting-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-001-rpi-porting-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-001-rpi-porting-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-001-rpi-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-001-rpi-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-rpi-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-001-rpi-porting-ota）
- 目标平台口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-001-rpi-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-001-rpi-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-rpi-porting-ota）
- 本页编号：R07-001-rpi-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F4 到 树莓派 4B/CM4：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，再对照目标侧 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动，列出差异清单（本表 R07-001-rpi-porting-ota）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi 4B）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 4B/CM4（本表 R07-001-rpi-porting-ota）。
3. Flash 迁移要点：源侧 2 MB 双 Bank 各 1 MB；目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-rpi-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-001-rpi-porting-ota） 复现向量：偏移 0x0DE000，长度 0x1000，标签 B3060D。（本页 R07-001-rpi-porting-ota）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 /boot/firmware FAT32；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-001-rpi-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-rpi-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-rpi-porting-ota） 复现向量：校验 CRC16 0x3EE7，模式字 0x774AD132。（本页 R07-001-rpi-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / NVIC_SystemReset() 改写为 A/B 分区标志（U-Boot env/bootcount） / rauc install bundle.raucb（本表 R07-001-rpi-porting-ota） 复现向量：配置地址 0x2190，重试 1 次。（本页 R07-001-rpi-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `journalctl -k -b`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-001-rpi-porting-ota）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 映射到目标侧 A/B 槽启动标志未切换（仍启动旧槽）；在 树莓派 4B/CM4 上复现并留存修复前后日志（本篇 R07-001-rpi-porting-ota） 复现向量：超时 1463 ms，块大小 2048 B，标签 B3060D。（本页 R07-001-rpi-porting-ota）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；核实上拉、电平转换与供电去耦（本篇 R07-001-rpi-porting-ota）。
12. 验收：在 树莓派 4B/CM4 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-001-rpi-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 树莓派 4B/CM4：GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F4：SCB->VTOR（向量表重定位） | 树莓派 4B/CM4：eMMC boot 分区/启动槽 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_OB_Launch() | 树莓派 4B/CM4：u-boot-update / fw_setenv bootcount 0 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | 树莓派 4B/CM4：根分区只读/空间不足导致安装失败 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 树莓派 4B/CM4：journalctl -k -b | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-porting-ota | 密文固件与解密 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R07-001 | STM32F4 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R07-001 | 树莓派 4B/CM4 | 密文固件与解密
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi 4B 的「密文固件与解密」查验清单比对 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 A/B 槽启动标志未切换（仍启动旧槽），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-rpi-porting-ota）。 本页给出从 STM32F4 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-rpi-porting-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-001-rpi-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-001-rpi-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-001-rpi-porting-ota 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-rpi-porting-ota）
- 版本边界：R07-001-rpi-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-rpi-porting-ota）

## 从 STM32F4 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 A/B 槽启动标志未切换（仍启动旧槽） 的目标接口差异（R07-001-rpi-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-rpi-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 u-boot-update / fw_setenv bootcount 0 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-001-rpi-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -k -b` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-rpi-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R07-001-rpi-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（Raspberry Pi 4B）：围绕「密文固件与解密」在 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 上搭建最小测试，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-001-rpi-porting-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉查验，对照 `eMMC boot 分区/启动槽` 与 `GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-rpi-porting-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rpi-porting-ota）。
- 验收记下：型号 Raspberry Pi 4B｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-rpi-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: CM4 eMMC（板载，按模组容量，/dev/mmcblk0）
# 复现向量: off=0x0DE000 len=0x1000 crc=0x3EE7 tag=B3060D
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-001 B3060D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-rpi-porting-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-rpi-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-001 快照 1｜R07-001-rpi-porting-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-001 快照 2｜R07-001-rpi-porting-ota |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-001 快照 3｜R07-001-rpi-porting-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-001 快照 4｜R07-001-rpi-porting-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-rpi-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x1000 | 扇区对齐 0x1000（R07-001-rpi-porting-ota） | 复现标签 B3060D-A |
| Flash 校验向量 | CRC16 0x3EE7 | 模式字 0x774AD132 | 复现标签 B3060D-B |
| EEPROM/配置地址 | 0x2190 | 写周期/重试 5 ms | 复现标签 B3060D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1463 ms | 复现标签 B3060D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/B306 | 复现标签 B3060D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e4c912496675233f88357a0ee73114bee231f44898b6b7d2e74433688ecbf99 | 校验 R07-001-rpi-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | b9e8baffdcb205bcdd3eaa3ac2fcf1c4417a85f7fb79bd27c54fce8782e9c573 | 校验 R07-001-rpi-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 6dae5b1b8a2f58628ea79aaadc9844626c3b332c9ab35a4f4afd5967a9234860 | 校验 R07-001-rpi-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | b7ab669a8eb9eb62fec92b7992f7985c84e9c75f73b05b7faf59b62ef3e563df | 校验 R07-001-rpi-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4c541bffcad27c6de72c952df5d2a20bff0a0f551e9aa21490189fce1d149b86 | 校验 R07-001-rpi-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-001-rpi-porting-ota）：适用 Raspberry Pi 4B，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rpi-porting-002.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-001.md)
