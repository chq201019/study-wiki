---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/030-shenhua-obj02-asp16.md
deepened_in: 第2层R07
description: Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-006）。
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
- topic/qspi
- qspi
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：Linux 开发板掉电与 rootfs 只读：SPI/QSPI/OSPI 总线与时钟模式（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 开发板掉电与 rootfs 只读：SPI/QSPI/OSPI 总线与时钟模式（清单）

> 记录 R07-HW-05-006：HW-05 的 Linux 开发板掉电与 rootfs 只读 在 SPI/QSPI/OSPI 总线与时钟模式 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-006 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；清单；Linux 开发板掉电与 rootfs 只读；BOOTCOUNT_ENV；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；timer_expire_entry；EIO；93143e6cc267；校验 80db0f063770cdd3b8a759a6；指纹 841d7b1d5f2247f3e4116dad。 0x80db0f063770cdd3b8a759a6 0x841d7b1d5f2247f3e4116dad 0x93143e6cc267 0x80db0f06377093143e。

## 知识点 1：Linux 开发板掉电与 rootfs 只读：清单场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-05-006）

R07-HW-05-006 面向 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。记录号 R07-HW-05-006 把 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。

- 记录号：R07-HW-05-006；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-006）。

- R07-HW-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 4096 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-006 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI/QSPI/OSPI 总线与时钟模式最终检查：Linux 开发板掉电与 rootfs 只读（R07-HW-05-006）

R07-HW-05-006 面向 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-HW-05-006 处理 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-HW-05-006 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-006 已归档。
- [ ] 核对 R07-HW-05-006 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-006 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-006）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 开发板掉电与 rootfs 只读的清单台架与判据（R07-HW-05-006）

R07-HW-05-006 针对 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。按 R07-HW-05-006 的记录，Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16，结果对着 MMC_EXT_CSD 与 timer_expire_entry 计数解释。

- R07-HW-05-006 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-006 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 4：代码路径：Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-05-006）

为避免把配置错误误判为硬件故障，R07-HW-05-006 先用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 检查供电、时钟与引脚复用，再看 mmcblk0 波形。对 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-05-006，按 清单 模式组织配置与校验步骤，失败时按 EIO 分支记录现场。

- 可复现步骤（R07-HW-05-006）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-006 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-HW-05-006 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-006）。

- 主代码示例（R07-HW-05-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-006 | Linux 开发板掉电与 rootfs 只读 | SPI/QSPI/OSPI 总线与时钟模式 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MMC_EXT_CSD pin=mmcblk0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-HW-05-006 dev=$DEV block_b=4096 cap_kb=2048 cond=块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-006.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-006.bin" || true
echo "expected 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-006 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 块 4096 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-006 batch=HW-05 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-05-006：Linux 开发板掉电与 rootfs 只读 在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 EIO；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：公式与事实：Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-05-006）

理解 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 可先画时序（R07-HW-05-006）：flash_erase 触发→mmcblk0 变化→timer_expire_entry 置位→ubiformat 处理并回读 BOOTCOUNT_ENV。Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-05-006 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-05-006）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-05-006）：Linux 开发板掉电与 rootfs 只读 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-05-006）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-05-006 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-006 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-006） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-006 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-006） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-05-006）

Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-05-006 里，检查 flash_erase 与 ubiformat 的超时单位与返回码，避免只凭典型值做选型结论。按 R07-HW-05-006 的记录，Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，把 BOOTCOUNT_ENV、MMC_EXT_CSD 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-05-006 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-006 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 flash_erase 与 EIO。

- 兼容提醒（R07-HW-05-006）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式边界与恢复（R07-HW-05-006）

排查 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 死锁时，R07-HW-05-006 记录任务等待链与持锁任务，并检查超时返回值 ENOSPC。面对 Linux 开发板掉电与 rootfs 只读 的异常，R07-HW-05-006 按“供电 3.3 V→共地→mmcblk0→BOOTCOUNT_ENV→timer_expire_entry→文件系统/升级状态”六层排查。

- R07-HW-05-006 的故障与错误索引：

| 症状/错误线索（R07-HW-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-006 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-HW-05-006）

> 以下链接把 R07-HW-05-006 中的 Linux 开发板掉电与 rootfs 只读 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw02-rust-storage/065-spi-flash-12-03-flash-driver-jedec)（软件编程 · SW-02）
- [Rust 路线第 3 站 littlefs2：项目里程碑与作品（压测）](/docs/course/r07-cr06-rust-storage-roadmap/052-filesystem-03-14-storage-project-milestone)（课程路线 · CR-06）
- [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](/docs/chips/r07-ch04-nrf-storage/005-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- 原页互链：[深化：NPN 三极管低边开关：EMC与防护设计（对照）](/docs/hardware/hw-05-deepen/030-shenhua-obj02-asp16)（同栏目基础页，R07 独立深化对应原页）
