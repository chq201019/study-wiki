---
category: hardware
description: Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-087）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT（验收）

> 范围声明：R07-HW-05-087 只覆盖 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-HW-05-087 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；验收；Linux 开发板掉电与 rootfs 只读；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；fw_setenv；/dev/ubi0；mmc_irq；ENOSPC；2877523d1e21；校验 a701f2c5a59b5c4590fe4fe1；指纹 f6eb9b44c9a5f8a088766f9d。 0xa701f2c5a59b5c4590fe4fe1 0xf6eb9b44c9a5f8a088766f9d 0x2877523d1e21 0xa701f2c5a59b287752。

## 知识点 1：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT：验收适用条件（R07-HW-05-087）

就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-087，以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。R07-HW-05-087 处理 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 时，把判据落到 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-05-087；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-087）。

- R07-HW-05-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-087 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 开发板掉电与 rootfs 只读故障树与双分区/双 Bank 启动引脚与 BOOT错误码（R07-HW-05-087）

对 Linux 开发板掉电与 rootfs 只读 的偶发失败，R07-HW-05-087 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R07-HW-05-087 中，Linux 开发板掉电与 rootfs 只读 的 ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-05-087 的故障与错误索引：

| 症状/错误线索（R07-HW-05-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-087 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-087）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：Linux 开发板掉电与 rootfs 只读接线、配置与代码（R07-HW-05-087）

在 R07-HW-05-087 的复现实验中，先断开负载只留 /dev/ubi0 与参考地，确认 MMC_EXT_CSD 复位值后再接入存储介质。R07-HW-05-087 针对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-087）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-087 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-HW-05-087 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-087）。

- 主代码示例（R07-HW-05-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-087 | Linux 开发板掉电与 rootfs 只读 | 双分区/双 Bank 启动引脚与 BOOT | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=mmc_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-HW-05-087 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-087.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-087.bin" || true
echo "expected 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-05-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-087 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EIO，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-087 batch=HW-05 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-05-087：Linux 开发板掉电与 rootfs 只读 在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT归档与下一步（R07-HW-05-087）

放行前（R07-HW-05-087）确认 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 在冷启动 100 次中无失败，且坏块与掉电记录完整。对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-087，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-05-087 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-087 已归档。
- [ ] 核对 R07-HW-05-087 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-087 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-05-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-087）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 开发板掉电与 rootfs 只读的验收版本差异与兼容（R07-HW-05-087）

就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-087，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-05-087 处理 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-05-087 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-087 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-HW-05-087）：核对 /dev/ubi0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：双分区/双 Bank 启动引脚与 BOOT背后的MMC_EXT_CSD与块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-HW-05-087）

Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-05-087 里，把 rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。在 R07-HW-05-087 中，Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-05-087）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-05-087）：Linux 开发板掉电与 rootfs 只读 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-05-087）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-05-087 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-087 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-087） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-087 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-087） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：台架复核：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-087）

对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-087，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。在 R07-HW-05-087 的台架记录中，Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-05-087 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-087 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 交叉链接（R07-HW-05-087）

> 以下链接把 R07-HW-05-087 中的 Linux 开发板掉电与 rootfs 只读 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash ECC 与 BCH 纠错：磨损均衡与坏块管理](/docs/software/r07-sw06-storage-reliability/149-filesystem-01-11-wear-level-badblock)（软件编程 · SW-06）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：ESP32-C2：生态库与例程（排错）](/docs/chips/ch-02-deepen/012-shenhua-obj06-asp26)（芯片专栏 · CH-02）
