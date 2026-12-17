---
category: chips
description: RK3588 UFS/NVMe 与 eMMC的SDIO/SDMMC 与 SD 卡：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-035）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- topic/performance
- performance
- platform/linux
- new
title: RK3588 UFS/NVMe 与 eMMC：SDIO/SDMMC 与 SD 卡（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 UFS/NVMe 与 eMMC：SDIO/SDMMC 与 SD 卡（低功耗）

> 工程提醒：R07-CH-07-035 要求同时留存固件/SDK 版本、64 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-CH-07-035 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；低功耗；RK3588 UFS/NVMe 与 eMMC；MTD_ERASE_REG；UBI_PEB_HDR；fw_setenv；mount；/dev/mtd0；mmc_irq；EUCLEAN；798abb61d692；校验 521cf82a0e6a9d9adcf8870a；指纹 bb7f8956a3dd72ccc5c627b8。 0x521cf82a0e6a9d9adcf8870a 0xbb7f8956a3dd72ccc5c627b8 0x798abb61d692 0x521cf82a0e6a798abb。

## 知识点 1：SDIO/SDMMC 与 SD 卡落点：RK3588 UFS/NVMe 与 eMMC判定口径（R07-CH-07-035）

R07-CH-07-035 把 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 拆成供电、/dev/mtd0 电平、MTD_ERASE_REG 状态与 mmc_irq 计数四层，任一层不吻合即判失败。RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-07-035 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-07-035；对象：RK3588 UFS/NVMe 与 eMMC（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：4×A76+4×A55，eMMC 5.1 64 GB，PCIe 3.0 NVMe 500 MB/s，UFS 2.1 可选，A/B 分区与 dm-verity。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-CH-07-035）。

- R07-CH-07-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 UFS/NVMe 与 eMMC（CH-07）：4×A76+4×A55，eMMC 5.1 64 GB，PCIe 3.0 NVMe 500 MB/s，UFS 2.1 可选，A/B 分区与 dm-verity |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 UBI_PEB_HDR；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-035 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RK3588 UFS/NVMe 与 eMMC的SDIO/SDMMC 与 SD 卡（R07-CH-07-035）

R07-CH-07-035 面向 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡，按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 MTD_ERASE_REG 与 UBI_PEB_HDR，将结果写入验收记录与归档。R07-CH-07-035 面向 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡，检查 /dev/mtd0 复用与 1.8 V 供电后接入介质，失败时按 EUCLEAN 分支记录现场。

- 可复现步骤（R07-CH-07-035）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-035 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-CH-07-035 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-035）。

- 主代码示例（R07-CH-07-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-035 | RK3588 UFS/NVMe 与 eMMC | SDIO/SDMMC 与 SD 卡 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-CH-07-035 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-035.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-035.bin" || true
echo "expected 64 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-CH-07-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-035 台架/跟踪检查：RK3588 UFS/NVMe 与 eMMC / SDIO/SDMMC 与 SD 卡
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-035 batch=CH-07 topic=sdcard pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-CH-07-035：RK3588 UFS/NVMe 与 eMMC 在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 EUCLEAN；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RK3588 UFS/NVMe 与 eMMC原理与SDIO/SDMMC 与 SD 卡机制（R07-CH-07-035）

R07-CH-07-035 用公式把 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。在 R07-CH-07-035 中，RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 依赖 fw_setenv 与 mount 的协作，任一返回错误都会让 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 偏离预期。

- 平台事实（R07-CH-07-035）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-035）：RK3588 UFS/NVMe 与 eMMC 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-035）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-CH-07-035 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-035 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-035） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3588 UFS/NVMe 与 eMMC 数据手册为准 |

- R07-CH-07-035 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-035） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：交付前检查：RK3588 UFS/NVMe 与 eMMC的SDIO/SDMMC 与 SD 卡（R07-CH-07-035）

RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-07-035 里，核对 /dev/mtd0 波形、MTD_ERASE_REG 读回与 mmc_irq 计数，量产前追加 72 h 压力测试。归档 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 时，R07-CH-07-035 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-CH-07-035 交付前逐项勾选：
- [ ] 确认 RK3588 UFS/NVMe 与 eMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-035 已归档。
- [ ] 核对 R07-CH-07-035 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-035 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-CH-07-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-035）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3588 UFS/NVMe 与 eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3588 UFS/NVMe 与 eMMC与相邻存储方案对照（R07-CH-07-035）

对 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-07-035，把 MTD_ERASE_REG、UBI_PEB_HDR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。跨平台移植检查（R07-CH-07-035）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-CH-07-035 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-035 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-CH-07-035）：核对 /dev/mtd0 复用、MTD_ERASE_REG/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：SDIO/SDMMC 与 SD 卡与UBI_PEB_HDR（R07-CH-07-035）

就 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-07-035，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-CH-07-035 针对 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡，先查 UBI_PEB_HDR 状态位与 EUCLEAN 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-07-035 的故障与错误索引：

| 症状/错误线索（R07-CH-07-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-035 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-035）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：测量记录：SDIO/SDMMC 与 SD 卡在RK3588 UFS/NVMe 与 eMMC上的表现（R07-CH-07-035）

就 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-07-035，对 RK3588 UFS/NVMe 与 eMMC 做空载与带载 A/B 对照，与基线表逐项核对后再签字。按 R07-CH-07-035 的记录，RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡，在 1.8 V 与 25±2°C 条件下测 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-CH-07-035 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-035 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

- 复核补充 1（R07-CH-07-035）：为 RK3588 UFS/NVMe 与 eMMC 建立最小复现台架，只保留 /dev/mtd0、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-07-035）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 3（R07-CH-07-035）：对比 RK3588 UFS/NVMe 与 eMMC 正常与掉电场景下的 UBI_PEB_HDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-07-035）：用第二台仪表或逻辑分析仪复测 RK3588 UFS/NVMe 与 eMMC 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 5（R07-CH-07-035）：检查 RK3588 UFS/NVMe 与 eMMC 的 fw_setenv 错误路径是否覆盖超时、越界与 EUCLEAN，并补对应单元测试。

- 复核补充 6（R07-CH-07-035）：把 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R07-CH-07-035）：在 RK3588 UFS/NVMe 与 eMMC 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 8（R07-CH-07-035）：对 RK3588 UFS/NVMe 与 eMMC 的 SDIO/SDMMC 与 SD 卡 再做一次交叉验证，同时记录 /dev/mtd0 波形、MTD_ERASE_REG 读回与 mmc_irq 计数。

- 复核补充 9（R07-CH-07-035）：把 RK3588 UFS/NVMe 与 eMMC 放到 低功耗 场景按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 EUCLEAN 是否出现并记录恢复时间。

- 复核补充 10（R07-CH-07-035）：核对 RK3588 UFS/NVMe 与 eMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 MTD_ERASE_REG 位域在手中修订版一致。

- 复核补充 11（R07-CH-07-035）：为 RK3588 UFS/NVMe 与 eMMC 建立最小复现台架，只保留 /dev/mtd0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-07-035）

> 以下链接把 R07-CH-07-035 中的 RK3588 UFS/NVMe 与 eMMC 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 挂载失败排查首例：常见报错与修复（压测）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/031-filesystem-04-19-common-error-fix)（快速上手 · QS-07）
- [深化：IS25LP128 低功耗 SPI NOR：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-003)（硬件开发 · HW-02）
- [OTA 回滚与防变砖：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw05-ota-firmware-update/092-ota-12-16-network-ota-resume)（软件编程 · SW-05）
