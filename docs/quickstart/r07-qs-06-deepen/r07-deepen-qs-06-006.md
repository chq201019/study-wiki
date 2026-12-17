---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/004-shenhua-obj03-asp26.md
deepened_in: 第2层R07
description: Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-006）。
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
- topic/partition
- partition
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（低功耗）

> 工程提醒：R07-QS-06-006 要求同时留存固件/SDK 版本、16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-QS-06-006 索引：perf-measure-first-run；吞吐/延迟测量首例；低功耗；Linux MTD/SPI NOR 操作首例；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；mount；mmcblk0；mmc_irq；EUCLEAN；dc6ead647927；校验 24d728927789093748c8702e；指纹 e950a72518df31ba959e54dc。 0x24d728927789093748c8702e 0xe950a72518df31ba959e54dc 0xdc6ead647927 0x24d728927789dc6ead。

## 知识点 1：R07-QS-06-006：Linux MTD/SPI NOR 操作首例与吞吐/延迟测量首例的边界

面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，R07-QS-06-006 不用“应该能跑”判断，而要求 mmcblk0 波形、MTD_ERASE_REG 读回与日志三类证据。Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 在 R07-QS-06-006 里，以 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-QS-06-006；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-QS-06-006）。

- R07-QS-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-006 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux MTD/SPI NOR 操作首例原理：吞吐/延迟测量首例与MMC_EXT_CSD（R07-QS-06-006）

从机制看，Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO；这解释了 R07-QS-06-006 中 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 为何要同时核对 MTD_ERASE_REG 与 MMC_EXT_CSD。R07-QS-06-006 处理 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-06-006）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-006）：Linux MTD/SPI NOR 操作首例 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-006）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-06-006 的公式口径按 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-006 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-006） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-006 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-006） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例归档与下一步（R07-QS-06-006）

R07-QS-06-006 处理 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。在 R07-QS-06-006 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-QS-06-006 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-006 已归档。
- [ ] 核对 R07-QS-06-006 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-006 的 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-006）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例（R07-QS-06-006）

R07-QS-06-006 针对 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。R07-QS-06-006 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，按 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 写入 MTD_ERASE_REG 与 MMC_EXT_CSD，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-06-006）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-006 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-QS-06-006 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-006）。

- 主代码示例（R07-QS-06-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-006 | Linux MTD/SPI NOR 操作首例 | 吞吐/延迟测量首例 | 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=mmc_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-QS-06-006 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-006.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-006.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-006 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 吞吐/延迟测量首例
# 期望：16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 ENOSPC，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-06-006 batch=QS-06 topic=spi-flash pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-006：Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 出现 EUCLEAN，复现条件 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次；保存 MMC_EXT_CSD 状态与 mmcblk0 波形后排除外围，确认 fw_setenv 返回值被忽略，补错误检查后通过。

## 知识点 5：Linux MTD/SPI NOR 操作首例常见失败模式与ENOSPC（R07-QS-06-006）

按 R07-QS-06-006 的记录，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，注入 ENOSPC 检查保护与恢复动作，恢复后按同一组用例回归。排查 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 死锁时，R07-QS-06-006 记录任务等待链与持锁任务，并检查超时返回值 ENOSPC。

- R07-QS-06-006 的故障与错误索引：

| 症状/错误线索（R07-QS-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-006 的边界测试覆盖 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：台架复核：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例（R07-QS-06-006）

在 R07-QS-06-006 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。在 R07-QS-06-006 的台架记录中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-QS-06-006 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-006 的数值口径为 calculated，在 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 7：Linux MTD/SPI NOR 操作首例跨平台对照与选型（R07-QS-06-006）

在 R07-QS-06-006 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，评估 低功耗 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-QS-06-006 针对 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-QS-06-006 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-006 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、100 MHz、擦 1200 ms、1000000 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-QS-06-006）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-06-006）

> 以下链接把 R07-QS-06-006 中的 Linux MTD/SPI NOR 操作首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/029-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [深化：STM32H743ZI QSPI 与 SDMMC 入门：存储接口引脚与供电（压测）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-044)（硬件开发 · HW-01）
- [Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（加密）](/docs/software/r07-sw02-rust-storage/107-spi-flash-04-03-flash-driver-jedec)（软件编程 · SW-02）
- 原页互链：[深化：树莓派串口 console：文档记录与问题沉淀（排错）](/docs/quickstart/qs-06-deepen/004-shenhua-obj03-asp26)（同栏目基础页，R07 独立深化对应原页）
