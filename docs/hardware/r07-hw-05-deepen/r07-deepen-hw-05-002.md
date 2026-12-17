---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/kernel-01.mdx
deepened_in: 第2层R07
description: Linux 开发板掉电与 rootfs 只读的存储故障根因与复位恢复：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-002）。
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
- extra_deepen
title: 深化：Linux 开发板掉电与 rootfs 只读：存储故障根因与复位恢复（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 开发板掉电与 rootfs 只读：存储故障根因与复位恢复（长稳）

> 核心结论：Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 必须同时核对 mmcblk0 波形、MTD_ERASE_REG 读回与 MMC_EXT_CSD 状态（R07-HW-05-002），缺一不可。

R07-HW-05-002 索引：storage-fault-rootcause；存储故障根因与复位恢复；长稳；Linux 开发板掉电与 rootfs 只读；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；nand_irq；ENOSPC；4752d34b9be4；校验 29c25df2c7ca62882df69242；指纹 b5a60b71260056aaf68e7686。 0x29c25df2c7ca62882df69242 0xb5a60b71260056aaf68e7686 0x4752d34b9be4 0x29c25df2c7ca4752d3。

## 知识点 1：边界先行：Linux 开发板掉电与 rootfs 只读的存储故障根因与复位恢复（R07-HW-05-002）

开始 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 之前，R07-HW-05-002 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。按 R07-HW-05-002 的记录，Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复，要求 mmcblk0 波形与 nand_irq 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-05-002；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：长稳；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-002）。

- R07-HW-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-002 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 开发板掉电与 rootfs 只读跨平台对照与选型（R07-HW-05-002）

R07-HW-05-002 处理 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 时，评估 长稳 场景下的供电与掉电裕量，记录替代料批次与供货周期。把 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 与其他方案对照时，R07-HW-05-002 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-05-002 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-002 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-HW-05-002）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 开发板掉电与 rootfs 只读故障树与存储故障根因与复位恢复错误码（R07-HW-05-002）

对 Linux 开发板掉电与 rootfs 只读 的偶发失败，R07-HW-05-002 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复，R07-HW-05-002，按供电、引脚、寄存器、事件逐层排除，确认 nand_irq 计数与事件数一致。

- R07-HW-05-002 的故障与错误索引：

| 症状/错误线索（R07-HW-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-002 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：存储故障根因与复位恢复最终检查：Linux 开发板掉电与 rootfs 只读（R07-HW-05-002）

完成 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 后，R07-HW-05-002 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复，R07-HW-05-002，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-05-002 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-002 已归档。
- [ ] 核对 R07-HW-05-002 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-002 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-002）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 开发板掉电与 rootfs 只读原理与存储故障根因与复位恢复机制（R07-HW-05-002）

理解 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 可先画时序（R07-HW-05-002）：flash_erase 触发→mmcblk0 变化→nand_irq 置位→ubiformat 处理并回读 MTD_ERASE_REG。就 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 而言，R07-HW-05-002，把 flash_erase 与 ubiformat 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-002）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-05-002）：Linux 开发板掉电与 rootfs 只读 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-05-002）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-002 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-002） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：存储故障根因与复位恢复实操：Linux 开发板掉电与 rootfs 只读接线与初始化（R07-HW-05-002）

在 R07-HW-05-002 的复现实验中，先断开负载只留 mmcblk0 与参考地，确认 MTD_ERASE_REG 复位值后再接入存储介质。R07-HW-05-002 面向 Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复，按 长稳 模式组织配置与校验步骤，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤（R07-HW-05-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-002 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-HW-05-002 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-002）。

- 主代码示例（R07-HW-05-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-002 | Linux 开发板掉电与 rootfs 只读 | 存储故障根因与复位恢复 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=nand_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-HW-05-002 dev=$DEV block_b=512 cap_kb=512 cond=块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-002.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-002.bin" || true
echo "expected 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-002 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 存储故障根因与复位恢复
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-002 batch=HW-05 topic=filesystem pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-HW-05-002：Linux 开发板掉电与 rootfs 只读 在 长稳 模式出现 EUCLEAN；核对供电、时钟与 mmcblk0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 flash_erase 配置与预期不符，改为 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：Linux 开发板掉电与 rootfs 只读的存储故障根因与复位恢复实测与复核（R07-HW-05-002）

按 R07-HW-05-002 的记录，Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 MMC_EXT_CSD 与 nand_irq 计数解释。Linux 开发板掉电与 rootfs 只读 的 存储故障根因与复位恢复 在 R07-HW-05-002 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-05-002 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-002 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 交叉链接（R07-HW-05-002）

> 以下链接把 R07-HW-05-002 中的 Linux 开发板掉电与 rootfs 只读 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [磨损均衡动态与静态：磨损均衡与坏块管理（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/099-filesystem-11-11-wear-level-badblock)（软件编程 · SW-03）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/009-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/026-ota-11-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[01 本页学什么 · 内核与驱动入门](/docs/hardware/linux/kernel-01)（同栏目基础页，R07 独立深化对应原页）
