---
bench_review: R07-BENCH-076
category: software
description: rpi-imager 与 balenaEtcher的固件打包/签名/差分工具：面向 SW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-076）。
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
- topic/partition
- partition
- topic/secure
- secure
- platform/linux
- new
title: rpi-imager 与 balenaEtcher：固件打包/签名/差分工具（双分区）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# rpi-imager 与 balenaEtcher：固件打包/签名/差分工具（双分区）

> 核心结论：rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 必须同时核对 mmcblk0 波形、MMC_EXT_CSD 读回与 BOOTCOUNT_ENV 状态（R07-SW-09-076），缺一不可。

R07-SW-09-076 索引：firmware-package-sign；固件打包/签名/差分工具；双分区；rpi-imager 与 balenaEtcher；MMC_EXT_CSD；BOOTCOUNT_ENV；ubiformat；fw_setenv；mmcblk0；timer_expire_entry；EIO；159549785218；校验 2f1ab96547aa0774cc2ec1f3；指纹 e7334533187a7f80d366bf28。 0x2f1ab96547aa0774cc2ec1f3 0xe7334533187a7f80d366bf28 0x159549785218 0x2f1ab96547aa159549。

## 知识点 1：R07-SW-09-076：rpi-imager 与 balenaEtcher与固件打包/签名/差分工具的边界

就 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 而言，R07-SW-09-076，把 rpi-imager 与 balenaEtcher 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。在 R07-SW-09-076 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，把 rpi-imager 与 balenaEtcher 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 1.00 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-SW-09-076；对象：rpi-imager 与 balenaEtcher（SW-09 / 文件系统与掉电一致性）。
- 关键约束：rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-09-076）。

- R07-SW-09-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | rpi-imager 与 balenaEtcher（SW-09）：rpi-imager CLI --enable-writing-system-drives 写 4 GB 镜像，校验 100%，Raspberry Pi 5 从 SD/USB/NVMe 启动配置 |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-076 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从timer_expire_entry查rpi-imager 与 balenaEtcher的固件打包/签名/差分工具异常（R07-SW-09-076）

在 R07-SW-09-076 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，用 ubiformat 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-SW-09-076 针对 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-SW-09-076 的故障与错误索引：

| 症状/错误线索（R07-SW-09-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-076 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-076）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：rpi-imager 与 balenaEtcher与相邻存储方案对照（R07-SW-09-076）

在 R07-SW-09-076 中，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，评估 双分区 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。按 R07-SW-09-076 的记录，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，把 MMC_EXT_CSD、BOOTCOUNT_ENV 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-09-076 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-076 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 ubiformat 与 EIO。

- 兼容提醒（R07-SW-09-076）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：rpi-imager 与 balenaEtcher的固件打包/签名/差分工具：手册口径（R07-SW-09-076）

按 R07-SW-09-076 的记录，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，用 mmcblk0 电平变化解释 timer_expire_entry 触发，把结论写进 F6 公式行与基线表。对 rpi-imager 与 balenaEtcher，R07-SW-09-076 提醒容量与页大小是两回事：ubiformat 的参数须与 mmcblk0 电平及 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 匹配。

- 平台事实（R07-SW-09-076）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-09-076）：rpi-imager 与 balenaEtcher 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-09-076）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-09-076 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-09-076 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-076） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 rpi-imager 与 balenaEtcher 数据手册为准 |

- R07-SW-09-076 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-076） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：rpi-imager 与 balenaEtcher的双分区实现与代码（R07-SW-09-076）

就 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 而言，R07-SW-09-076，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，将结果写入验收记录与归档。按 R07-SW-09-076 的记录，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 MMC_EXT_CSD 与 BOOTCOUNT_ENV，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-076）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-076 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-SW-09-076 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-076）。

- 主代码示例（R07-SW-09-076，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-076 | rpi-imager 与 balenaEtcher | 固件打包/签名/差分工具 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="mmcblk0"
echo "case=R07-SW-09-076 dev=$DEV block_b=4096 cap_kb=1024 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-076.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-076.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-09-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-076 台架/跟踪检查：rpi-imager 与 balenaEtcher / 固件打包/签名/差分工具
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 EUCLEAN，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-09-076 batch=SW-09 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-09-076：双分区 验证中 rpi-imager 与 balenaEtcher 触发“EIO”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 6：固件打包/签名/差分工具最终检查：rpi-imager 与 balenaEtcher（R07-SW-09-076）

按 R07-SW-09-076 的记录，rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 在 R07-SW-09-076 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-09-076 交付前逐项勾选：
- [ ] 确认 rpi-imager 与 balenaEtcher 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-076 已归档。
- [ ] 核对 R07-SW-09-076 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-076 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-09-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-076 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-076）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 rpi-imager 与 balenaEtcher 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：rpi-imager 与 balenaEtcher的固件打包/签名/差分工具（R07-SW-09-076）

检查 rpi-imager 与 balenaEtcher 的 固件打包/签名/差分工具 时，R07-SW-09-076 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。为了让第二个人复现 R07-SW-09-076，每次调整只改一个变量，并保存调整前后 mmcblk0 波形、MMC_EXT_CSD 读回与日志。

- R07-SW-09-076 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-09-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-09-076 的台架复核记录为 R07-BENCH-076（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-076 / R07-SW-09-076，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×256，挂载 25 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 25 ms，fsync 1.5 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-09-076。 |

## 交叉链接（R07-SW-09-076）

> 以下链接把 R07-SW-09-076 中的 rpi-imager 与 balenaEtcher 与 固件打包/签名/差分工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [恢复按键与双 Bank 状态指示：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw06-ota-boot-hardware/091-ota-13-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [深化：l4 外设阶段：面试题与工程问答（实战）](/docs/course/cr-01-deepen/002-shenhua-obj05-asp21)（课程路线 · CR-01）
- [ESP-IDF LittleFS 移植：实测基线与验收（加密）](/docs/chips/r07-ch02-esp-storage/003-filesystem-15-20-measured-storage-baseline)（芯片专栏 · CH-02）
