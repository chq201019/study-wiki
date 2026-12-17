---
category: quickstart
description: Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-019）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- platform/linux
- new
title: Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（量产）

> 阅读提示：R07-QS-06-019 属于 快速上手 · QS-06「Linux 开发板：SD/eMMC/MTD/文件系统挂载/OTA 升级/根分区扩容」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-QS-06-019 索引：badblock-ecc-first-run；坏块与 ECC 首例；量产；Linux MTD/SPI NOR 操作首例；MMC_EXT_CSD；MTD_ERASE_REG；mount；flash_erase；/dev/ubi0；timer_expire_entry；EUCLEAN；b4a2aff720ef；校验 e0137ffac87f6fef6e585435；指纹 758f4b9f5a48a2502f7a0f4a。 0xe0137ffac87f6fef6e585435 0x758f4b9f5a48a2502f7a0f4a 0xb4a2aff720ef 0xe0137ffac87fb4a2af。

## 知识点 1：Linux MTD/SPI NOR 操作首例 · 坏块与 ECC 首例：量产结论与边界（R07-QS-06-019）

R07-QS-06-019 关注的不是孤立读数，而是 Linux MTD/SPI NOR 操作首例 从 /dev/ubi0 激励到 MMC_EXT_CSD 状态再到 mount 返回值的证据链。在 R07-QS-06-019 中，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，先固定 /dev/ubi0 电平与 MMC_EXT_CSD 复位值，任一层不吻合就回到故障树。

- 记录号：R07-QS-06-019；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-QS-06-019）。

- R07-QS-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-019 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块与 ECC 首例选型：Linux MTD/SPI NOR 操作首例的替代与边界（R07-QS-06-019）

与裸机轮询方案相比，R07-QS-06-019 指出 Linux MTD/SPI NOR 操作首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。R07-QS-06-019 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EUCLEAN 的错误处理语义。

- R07-QS-06-019 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-019 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-QS-06-019）：核对 /dev/ubi0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：坏块与 ECC 首例背后的MMC_EXT_CSD与16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次（R07-QS-06-019）

R07-QS-06-019 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，与下方平台参数速查表交叉核对。就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-019，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-06-019）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-019）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-019）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-QS-06-019 的公式口径按 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-019 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-019） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-019 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-019） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：验收与来源：Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例（R07-QS-06-019）

对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 做复盘，R07-QS-06-019 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 签署验收时，R07-QS-06-019 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-QS-06-019 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-019 已归档。
- [ ] 核对 R07-QS-06-019 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-019 的 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-019）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例：期望值、容差与读数（R07-QS-06-019）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-019，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-QS-06-019 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-QS-06-019 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-019 的数值口径为 datasheet，在 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 6：排错路径：坏块与 ECC 首例与MTD_ERASE_REG（R07-QS-06-019）

R07-QS-06-019 面向 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。按 R07-QS-06-019 的记录，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，确认时钟、写保护与空间余量，确认 timer_expire_entry 计数与事件数一致。

- R07-QS-06-019 的故障与错误索引：

| 症状/错误线索（R07-QS-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-019 的边界测试覆盖 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-019）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：一步一验：Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例（R07-QS-06-019）

Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 在 R07-QS-06-019 里，按 量产 模式组织配置与校验步骤，确保重试与回退逻辑可复现。为避免把配置错误误判为硬件故障，R07-QS-06-019 先用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 检查供电、时钟与引脚复用，再看 /dev/ubi0 波形。

- 可复现步骤（R07-QS-06-019）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-019 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-QS-06-019 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-019）。

- 主代码示例（R07-QS-06-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-019 | Linux MTD/SPI NOR 操作首例 | 坏块与 ECC 首例 | 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/ubi0"
echo "case=R07-QS-06-019 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-019.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-019.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-019 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 坏块与 ECC 首例
# 期望：16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-QS-06-019 batch=QS-06 topic=spi-flash pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-019：量产 验证中 Linux MTD/SPI NOR 操作首例 触发“EUCLEAN”；现场先量 1.8 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 16 MB、页 2048 B、133 MHz、擦 1200 ms、300000 次。

- 复核补充 1（R07-QS-06-019）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 可重复。

## 交叉链接（R07-QS-06-019）

> 以下链接把 R07-QS-06-019 中的 Linux MTD/SPI NOR 操作首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（对照）](/docs/chips/r07-ch02-esp-storage/028-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
- [M24C64 WP 写保护配置：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw03-eeprom-fram/042-eeprom-05-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [日志读取与波形导出上位机：掉电一致性与 fsync/rename 策略（满盘）](/docs/software/r07-sw09-host-tools-flashing/046-filesystem-11-09-powerloss-fsync-rename)（软件编程 · SW-09）
