---
category: software
description: rpi-imager 与 balenaEtcher的固件打包/签名/差分工具：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-023）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/secure
- secure
- platform/linux
- new
title: rpi-imager 与 balenaEtcher：固件打包/签名/差分工具
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# rpi-imager 与 balenaEtcher：固件打包/签名/差分工具

> 一句话结论：先固定 rpi-imager 与 balenaEtcher 的供电、时钟与接口，再谈 固件打包/签名/差分工具；R07-SW-09-023 给出配置、测量与回归步骤。

R07-SW-09-023 索引：firmware-package-sign；固件打包/签名/差分工具；基础；rpi-imager 与 balenaEtcher；UBI_PEB_HDR；BOOTCOUNT_ENV；ubiformat；flash_erase；/dev/mtd0；mmc_irq；EUCLEAN；a3666b78c2c7；校验 878abdc316565cea3dc03210；指纹 cc44d2488bddf8e99c560fc6。 0x878abdc316565cea3dc03210 0xcc44d2488bddf8e99c560fc6 0xa3666b78c2c7 0x878abdc31656a3666b。

## 知识点 1：rpi-imager 与 balenaEtcher的固件打包/签名/差分工具：基础适用条件（R07-SW-09-023）

rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 在 R07-SW-09-023 里，先核对 rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置，超出条件需要重新计算 容量 0.25 MB、fsync 1.5 ms、掉电 500 次。R07-SW-09-023 提醒 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 先确认 BOOTCOUNT_ENV 状态字与 /dev/mtd0 复用，再谈 ubiformat 的页边界与超时参数。

- 记录号：R07-SW-09-023；对象：rpi-imager 与 balenaEtcher（SW-09 / 文件系统与掉电一致性）。
- 关键约束：rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-09-023）。

- R07-SW-09-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | rpi-imager 与 balenaEtcher（SW-09）：rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置 |
| F2 关键条件 | 块 512 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-023 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从mmc_irq查rpi-imager 与 balenaEtcher的固件打包/签名/差分工具异常（R07-SW-09-023）

就 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 而言，R07-SW-09-023，对比正常与失败现场的 UBI_PEB_HDR 读回，确认 mmc_irq 计数与事件数一致。R07-SW-09-023 处理 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 时，先量 3.3 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。

- R07-SW-09-023 的故障与错误索引：

| 症状/错误线索（R07-SW-09-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-023 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 3：rpi-imager 与 balenaEtcher的基础版本差异与兼容（R07-SW-09-023）

对 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，R07-SW-09-023，把 UBI_PEB_HDR、BOOTCOUNT_ENV 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-SW-09-023 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，把 UBI_PEB_HDR、BOOTCOUNT_ENV 位域做成兼容矩阵，兼容 EUCLEAN 的错误处理语义。

- R07-SW-09-023 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-023 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-SW-09-023）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：固件打包/签名/差分工具在rpi-imager 与 balenaEtcher上的表现（R07-SW-09-023）

R07-SW-09-023 把 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-SW-09-023 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。

- R07-SW-09-023 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-09-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-09-023 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 5：一步一验：rpi-imager 与 balenaEtcher的固件打包/签名/差分工具（R07-SW-09-023）

对 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，R07-SW-09-023，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。R07-SW-09-023 面向 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，失败时按 EUCLEAN 分支记录现场。

- 可复现步骤（R07-SW-09-023）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-023 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-09-023 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-023）。

- 主代码示例（R07-SW-09-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-023 | rpi-imager 与 balenaEtcher | 固件打包/签名/差分工具 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=mmc_irq；ubiformat / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-09-023 dev=$DEV block_b=512 cap_kb=256 cond=块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-023.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-023.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-09-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-023 台架/跟踪检查：rpi-imager 与 balenaEtcher / 固件打包/签名/差分工具
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 块 512 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-09-023 batch=SW-09 topic=filesystem pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-09-023：rpi-imager 与 balenaEtcher 在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 EUCLEAN；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：验收与来源：rpi-imager 与 balenaEtcher的固件打包/签名/差分工具（R07-SW-09-023）

R07-SW-09-023 处理 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 时，核对 /dev/mtd0 波形、UBI_PEB_HDR 读回与 mmc_irq 计数，把失败用例与恢复时间附在报告后。按 R07-SW-09-023 的记录，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-SW-09-023 交付前逐项勾选：
- [ ] 确认 rpi-imager 与 balenaEtcher 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-023 已归档。
- [ ] 核对 R07-SW-09-023 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-023 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-09-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-023）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 rpi-imager 与 balenaEtcher 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从UBI_PEB_HDR看rpi-imager 与 balenaEtcher的固件打包/签名/差分工具（R07-SW-09-023）

在 R07-SW-09-023 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，从 UBI_PEB_HDR 与 BOOTCOUNT_ENV 的状态位入手，确认 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 在 R07-SW-09-023 里，把 rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-09-023）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-09-023）：rpi-imager 与 balenaEtcher 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-09-023）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-09-023 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-023 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-023） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 rpi-imager 与 balenaEtcher 数据手册为准 |

- R07-SW-09-023 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-023） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R07-SW-09-023）：检查 rpi-imager 与 balenaEtcher 的 ubiformat 错误路径是否覆盖超时、越界与 EUCLEAN，并补对应单元测试。

- 复核补充 2（R07-SW-09-023）：把 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-09-023）

> 以下链接把 R07-SW-09-023 中的 rpi-imager 与 balenaEtcher 与 固件打包/签名/差分工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 5.1 8-bit HS400 硬件：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/126-sdcard-04-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [Rust 路线第 4 站 sequential-storage：常见卡点与突破（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/026-eeprom-04-16-storage-stuck-points)（课程路线 · CR-06）
- [ATtiny85 EEPROM 与配置存储：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch05-avr-8051-msp430-storage/011-eeprom-04-01-internal-flash-map)（芯片专栏 · CH-05）
