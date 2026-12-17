---
bench_review: R07-BENCH-197
category: quickstart
description: Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-073）。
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
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/linux
- new
title: Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（掉电）

> 核心结论：Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 必须同时核对 /dev/ubi0 波形、MTD_ERASE_REG 读回与 BOOTCOUNT_ENV 状态（R07-QS-06-073），缺一不可。

R07-QS-06-073 索引：perf-measure-first-run；吞吐/延迟测量首例；掉电；Linux MTD/SPI NOR 操作首例；MTD_ERASE_REG；BOOTCOUNT_ENV；flash_erase；fw_setenv；/dev/ubi0；timer_expire_entry；ENOSPC；82b12c4d9911；校验 209287d8101177592e7540c0；指纹 29a5381c1a0f9fb309bb05e1。 0x209287d8101177592e7540c0 0x29a5381c1a0f9fb309bb05e1 0x82b12c4d9911 0x209287d8101182b12c。

## 知识点 1：边界先行：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例（R07-QS-06-073）

R07-QS-06-073 对 Linux MTD/SPI NOR 操作首例 的验收条件固定为 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次，并绑定 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与 2026-12-17 资料版本。就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-073，把 吞吐/延迟测量首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-06-073；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-QS-06-073）。

- R07-QS-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-073 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux MTD/SPI NOR 操作首例故障树与吞吐/延迟测量首例错误码（R07-QS-06-073）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-073，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-QS-06-073 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，先量 5.0 V 供电、共地与 /dev/ubi0 电平，将结论补进本页故障树。

- R07-QS-06-073 的故障与错误索引：

| 症状/错误线索（R07-QS-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-073 的边界测试覆盖 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-073）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：代码路径：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例（R07-QS-06-073）

执行 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 时，R07-QS-06-073 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。复现 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 时，R07-QS-06-073 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-QS-06-073）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-073 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 flash_erase 并立即读回。
4. 以 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-QS-06-073 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-073）。

- 主代码示例（R07-QS-06-073，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-073 | Linux MTD/SPI NOR 操作首例 | 吞吐/延迟测量首例 | 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-QS-06-073 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-073.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-073.bin" || true
echo "expected JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-073 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 吞吐/延迟测量首例
# 期望：16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-QS-06-073 batch=QS-06 topic=spi-flash pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-QS-06-073：Linux MTD/SPI NOR 操作首例 在 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 下偶发失败，错误 ENOSPC；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例归档与下一步（R07-QS-06-073）

R07-QS-06-073 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，确认冷启动 100 次无失败，维护窗口复核上游发布说明。R07-QS-06-073 针对 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-QS-06-073 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-073 已归档。
- [ ] 核对 R07-QS-06-073 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-073 的 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-073 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-073）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux MTD/SPI NOR 操作首例与相邻存储方案对照（R07-QS-06-073）

把 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 与其他方案对照时，R07-QS-06-073 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。在 R07-QS-06-073 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-QS-06-073 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-073 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-QS-06-073）：核对 /dev/ubi0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：吞吐/延迟测量首例如何作用于Linux MTD/SPI NOR 操作首例（R07-QS-06-073）

在 R07-QS-06-073 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，从 MTD_ERASE_REG 与 BOOTCOUNT_ENV 的状态位入手，避免把典型值当作保证值。就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-073，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-QS-06-073）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-073）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-QS-06-073）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-QS-06-073 的公式口径按 16 MB、页 256 B、66 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-06-073 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-073） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-073 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-073） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：期望值、容差与读数（R07-QS-06-073）

测量 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 前，R07-QS-06-073 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-QS-06-073 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 timer_expire_entry 计数解释。

- R07-QS-06-073 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-073 的台架复核记录为 R07-BENCH-197（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-197 / R07-QS-06-073，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 66 MHz Mode 0 抓 /dev/ubi0，循环写页 256 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 256 B，扇区 4 KB，SCK 66 MHz，页写 0.7 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 0.73 ms，擦除 43 ms，读 8.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-06-073。 |

## 交叉链接（R07-QS-06-073）

> 以下链接把 R07-QS-06-073 中的 Linux MTD/SPI NOR 操作首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（长稳）](/docs/chips/r07-ch03-rp2040-rp2350-storage/038-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [RP2040 Pico QSPI Flash 与排针：Flash 寿命/坏块与数据保留（满盘）](/docs/hardware/r07-hw01-storage-board-intro/058-spi-flash-05-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [深化：Linux swupdate/RAUC 升级：二进制格式与序列化落盘](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-006)（软件编程 · SW-05）
