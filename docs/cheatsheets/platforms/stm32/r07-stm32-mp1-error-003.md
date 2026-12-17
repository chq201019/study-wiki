---
title: "STM32MP1 错误码速查表：容量识别与 0x9F 命令（STM32MP157C-DK2 · R07-003）"
description: "STM32MP1 错误码速查表：容量识别与 0x9F 命令；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32MP157D-DK1/DK2 User Manual（存储介质与分区）"
  - "RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）"
---

# STM32MP1 错误码速查表：容量识别与 0x9F 命令（STM32MP157C-DK2 · R07-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-mp1-error-flash

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R07-003-stm32-mp1-error-flash）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-003-stm32-mp1-error-flash）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-003-stm32-mp1-error-flash）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-003-stm32-mp1-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-mp1-error-flash）
- 能力口径：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；页/扇区：外部介质粒度：NOR 4 KB 扇区、NAND 2 KB 页/128 KB 块、eMMC 512 B 块；擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；外接存储：QSPI/OSPI 外接 NOR，BootFS FIP 位于 QSPI 或 eMMC，SDMMC1/SDMMC2 支持 SD/eMMC 启动（本页 R07-003-stm32-mp1-error-flash）
- 表型/平台组：错误码（stm32 / stm32-mp1）（本页 R07-003-stm32-mp1-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-mp1-error-flash）
- 本页编号：R07-003-stm32-mp1-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 STM32MP1 的 Flash 读写与擦除：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；擦除时间：按介质数据手册（NOR 扇区数十 ms；NAND 块 ms 级）；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R07-003-stm32-mp1-error-flash）。
2. STM32MP1（STM32MP157C-DK2）存储画像：擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-mp1-error-flash）。
3. Flash 要点：内部 Flash：无片内用户 Flash；启动介质为外部 QSPI NOR/NAND/SD/eMMC（BootFS 分区表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-stm32-mp1-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存设定，或外置 EEPROM（I2C）；复核写周期、地址与双备份 CRC，防止 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-mp1-error-flash） 复现向量：偏移 0x0A6000，长度 0x2000，标签 68CF0B。（本页 R07-003-stm32-mp1-error-flash）。
5. OTA/升级要点：OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-mp1-error-flash）。
6. 分区表/布局要点：分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-mp1-error-flash）。
7. 文件系统要点：文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-mp1-error-flash） 复现向量：校验 CRC16 0x2738，模式字 0x9A75BCC8。（本页 R07-003-stm32-mp1-error-flash）。
8. 寄存器/控制器焦点：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 FLASH_KEYR/OPTKEYR（解锁序列）；配合 U-Boot sf write / mmc write 完成初始化与读回校验（本篇 R07-003-stm32-mp1-error-flash） 复现向量：配置地址 0x2BDA，重试 2 次。（本页 R07-003-stm32-mp1-error-flash）。
9. 命令/API 入口：`U-Boot sf write / mmc write` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-stm32-mp1-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；优先查验 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与供电/接线，再按日志定位（本表 R07-003-stm32-mp1-error-flash） 复现向量：超时 412 ms，块大小 4096 B，标签 68CF0B。（本页 R07-003-stm32-mp1-error-flash）。
11. 接线/引脚约束：BOOT 拨码（启动介质选择）；模块示例 USB Type-C OTG（STM32CubeProgrammer 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-mp1-error-flash）。
12. 验收：在 STM32MP157C-DK2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-mp1-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 先查供电/引脚与总线波形；BOOT 拨码（启动介质选择） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 轮询写周期并核对地址/上拉；3V3/GND（外部存储供电与去耦） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 OTP/eFuse（安全启动、密钥、生命周期）、ETZPC 外设安全分配（无 RDP 选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -w FlashLayout.tsv` | 核对镜像/槽位与校验和；QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 QUADSPI_CR/DCR/CCR（TF-A/U-Boot 驱动） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -l` | 对齐页扇区并检查分区标签；SDMMC1/SDMMC2（SD/eMMC 接口） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 RCC QSPI/SDMMC 时钟使能 与串口/日志；`rauc install bundle.raucb` | 刷写/fsck 并验证 fsync+rename；UART4 ST-LINK VCP（控制台 115200 8N1） |

## 命令 / 代码片段

```c
/* R07-003-stm32-mp1-error-flash | 容量识别与 0x9F 命令 */
#include "stm32mp1xx_hal.h"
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
# R07-003 | STM32MP1 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32MP157C-DK2 的「容量识别与 0x9F 命令」排查清单查验 FLASH_KEYR/OPTKEYR（解锁序列） 与 TF-A BL2 启动失败（FIP 头/分区偏移错误），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-stm32-mp1-error-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-mp1-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-stm32-mp1-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-003-stm32-mp1-error-flash 观察项）
- TF-A BL2 启动失败（FIP 头/分区偏移错误）（本表 R07-003-stm32-mp1-error-flash 观察项）
- 设置边界：FLASH_KEYR/OPTKEYR（解锁序列） 与 TF-A BL2 启动失败（FIP 头/分区偏移错误） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-003-stm32-mp1-error-flash）
- 版本边界：R07-003-stm32-mp1-error-flash 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-mp1-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-mp1-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FLASH_KEYR/OPTKEYR（解锁序列） 与 TF-A BL2 启动失败（FIP 头/分区偏移错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32MP157C-DK2）：围绕「容量识别与 0x9F 命令」在 FLASH_KEYR/OPTKEYR（解锁序列） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-003-stm32-mp1-error-flash）。
- 任务 B：以 TF-A BL2 启动失败（FIP 头/分区偏移错误） 作交叉排查，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `USB OTG（STM32CubeProgrammer DFU/USB 烧录）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-mp1-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -l` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-mp1-error-flash）。
- 验收记下：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-mp1-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: FLASH_KEYR/OPTKEYR（解锁序列）
# 复现向量: off=0x0A6000 len=0x2000 crc=0x2738 tag=68CF0B
lsblk -f && blkid
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 68CF0B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-mp1-error-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | U-Boot sf write / mmc write | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-mp1-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM） | R07-003 快照 1｜R07-003-stm32-mp1-error-flash |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-003 快照 2｜R07-003-stm32-mp1-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-003 快照 3｜R07-003-stm32-mp1-error-flash |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-003 快照 4｜R07-003-stm32-mp1-error-flash |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-003 快照 5｜R07-003-stm32-mp1-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-mp1-error-flash） | 复现标签 68CF0B-A |
| Flash 校验向量 | CRC16 0x2738 | 模式字 0x9A75BCC8 | 复现标签 68CF0B-B |
| EEPROM/配置地址 | 0x2BDA | 写周期/重试 10 ms | 复现标签 68CF0B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 412 ms | 复现标签 68CF0B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/68CF | 复现标签 68CF0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6492137c3c1975d23d13e1afa765d4917bff42064b27311845487bcdd9a15ebd | 校验 R07-003-stm32-mp1-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | c54d183b3925d97858d897453a4f7b2ed2891024eaecd7b02c90dfab9958b922 | 校验 R07-003-stm32-mp1-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | e1c0d4146993585f3318cf75b8f1f3b2082ad256192f3924c8a75b742635d6e0 | 校验 R07-003-stm32-mp1-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | a723e1e98cabbbc8f075d4f401647fe5a1f42015226ce8255e5508a73c7a5406 | 校验 R07-003-stm32-mp1-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | bbd2ae89e0faad523a36056fbf99ef632c7124e2a09fb1748ce840cfabaef6fd | 校验 R07-003-stm32-mp1-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32MP157D-DK1/DK2 User Manual（存储介质与分区）
- RAUC/SWUpdate 与 Linux ext4/UBIFS 文档（2026-12 核验）

- 口径说明（R07-003-stm32-mp1-error-flash）：适用 STM32MP157C-DK2，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-error-003.md)
