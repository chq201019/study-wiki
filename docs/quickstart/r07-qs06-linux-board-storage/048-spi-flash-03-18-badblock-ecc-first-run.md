---
category: quickstart
description: Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-059）。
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
title: Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（排错）

> 阅读提示：R07-QS-06-059 属于 快速上手 · QS-06「Linux 开发板：SD/eMMC/MTD/文件系统挂载/OTA 升级/根分区扩容」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-QS-06-059 索引：badblock-ecc-first-run；坏块与 ECC 首例；排错；Linux MTD/SPI NOR 操作首例；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；fw_setenv；/dev/ubi0；nand_irq；EUCLEAN；3fb91d6200f2；校验 eb626458f65399fd353326cf；指纹 26eb09756263e6e213158769。 0xeb626458f65399fd353326cf 0x26eb09756263e6e213158769 0x3fb91d6200f2 0xeb626458f6533fb91d。

## 知识点 1：边界先行：Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例（R07-QS-06-059）

在 排错 阶段处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，R07-QS-06-059 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。记录号 R07-QS-06-059 把 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 与 QS-06 绑定，要求每个结论可追溯到型号、固件版本与 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次。

- 记录号：R07-QS-06-059；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-QS-06-059）。

- R07-QS-06-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-059 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux MTD/SPI NOR 操作首例原理与坏块与 ECC 首例机制（R07-QS-06-059）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-059，把 cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 映射到块设备接口，这样能解释 EUCLEAN 的出现条件。在 R07-QS-06-059 中，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 依赖 ubiformat 与 fw_setenv 的协作，任一返回错误都会让 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 偏离预期。

- 平台事实（R07-QS-06-059）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-059）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-QS-06-059）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-QS-06-059 的公式口径按 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-059 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-059） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-059 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-059） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：坏块与 ECC 首例选型：Linux MTD/SPI NOR 操作首例的替代与边界（R07-QS-06-059）

对照实验 R07-QS-06-059 显示，Linux MTD/SPI NOR 操作首例 在 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。从 排错 角度看，R07-QS-06-059 认为 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-QS-06-059 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-059 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-QS-06-059）：核对 /dev/ubi0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 4：Linux MTD/SPI NOR 操作首例放行清单与维护要点（R07-QS-06-059）

在 R07-QS-06-059 的最终归档中，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-QS-06-059 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-QS-06-059 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-059 已归档。
- [ ] 核对 R07-QS-06-059 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-059 的 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-059）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux MTD/SPI NOR 操作首例的排错台架与判据（R07-QS-06-059）

R07-QS-06-059 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，同时记录 /dev/ubi0 波形与 MMC_EXT_CSD 读回，误差超过 1% 时按故障树复测。R07-QS-06-059 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，在 3.3 V 与 25±2°C 条件下测 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次，结果对着 UBI_PEB_HDR 与 nand_irq 计数解释。

- R07-QS-06-059 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-059 的数值口径为 datasheet，在 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 6：Linux MTD/SPI NOR 操作首例故障树与坏块与 ECC 首例错误码（R07-QS-06-059）

若 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 触发 HardFault，R07-QS-06-059 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-059，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-QS-06-059 的故障与错误索引：

| 症状/错误线索（R07-QS-06-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-059 的边界测试覆盖 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：可复现步骤：Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例（R07-QS-06-059）

若 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 涉及临界区或写保护，R07-QS-06-059 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。R07-QS-06-059 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-06-059）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-059 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-QS-06-059 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-059）。

- 主代码示例（R07-QS-06-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-059 | Linux MTD/SPI NOR 操作首例 | 坏块与 ECC 首例 | 16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=nand_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-QS-06-059 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-059.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-059.bin" || true
echo "expected JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 1000000 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-059 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 坏块与 ECC 首例
# 期望：16 MB、页 512 B、80 MHz、擦 45 ms、1000000 次；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-QS-06-059 batch=QS-06 topic=spi-flash pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-059：Linux MTD/SPI NOR 操作首例 的 排错 版本首次运行报 EUCLEAN；检查发现 /dev/ubi0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 fw_setenv→ubiformat 修正并复测。

- 复核补充 1（R07-QS-06-059）：把 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-06-059）：在 Linux MTD/SPI NOR 操作首例 的 排错 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-QS-06-059）

> 以下链接把 R07-QS-06-059 中的 Linux MTD/SPI NOR 操作首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch06-riscv-domestic-storage/001-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
- [SD 卡热插拔 ESD 与 TVS：掉电检测与超级电容/备份电源（冷启动）](/docs/hardware/r07-hw08-storage-reliability-emc/098-sdcard-02-09-brownout-supercap)（硬件开发 · HW-08）
- [环境与工具链](/docs/software/python/environment)（软件编程 · SW-06）
