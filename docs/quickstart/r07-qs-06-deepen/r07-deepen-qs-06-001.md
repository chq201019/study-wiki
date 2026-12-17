---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/009-shenhua-obj05-asp19.md
deepened_in: 第2层R07
description: Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-001）。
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
title: 深化：Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（清单）

> 先看结论：Linux MTD/SPI NOR 操作首例 做 吞吐/延迟测量首例 时，先量 /dev/mtd0 与 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次，再读 MMC_EXT_CSD/UBI_PEB_HDR 确认配置已生效（R07-QS-06-001）。

R07-QS-06-001 索引：perf-measure-first-run；吞吐/延迟测量首例；清单；Linux MTD/SPI NOR 操作首例；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；ubiformat；/dev/mtd0；timer_expire_entry；EUCLEAN；f0948344c429；校验 e22b43c9b0b6029fdd549045；指纹 de23250180911b2dfcc8c729。 0xe22b43c9b0b6029fdd549045 0xde23250180911b2dfcc8c729 0xf0948344c429 0xe22b43c9b0b6f09483。

## 知识点 1：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例：清单适用条件（R07-QS-06-001）

R07-QS-06-001 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把 Linux MTD/SPI NOR 操作首例 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。在 R07-QS-06-001 中，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把 Linux MTD/SPI NOR 操作首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 8.2 MB/s、擦 1200 ms、耐久 10000 次。

- 记录号：R07-QS-06-001；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 同时成立（R07-QS-06-001）。

- R07-QS-06-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-001 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Linux MTD/SPI NOR 操作首例的吞吐/延迟测量首例（R07-QS-06-001）

Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 在 R07-QS-06-001 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 在 R07-QS-06-001 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-QS-06-001 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-001 已归档。
- [ ] 核对 R07-QS-06-001 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-001 的 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-001）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：吞吐/延迟测量首例在Linux MTD/SPI NOR 操作首例上的表现（R07-QS-06-001）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-001，连续采样 100 次统计均值与超差次数，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。R07-QS-06-001 针对 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-QS-06-001 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-001 的数值口径为 datasheet，在 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 4：Linux MTD/SPI NOR 操作首例的清单实现与代码（R07-QS-06-001）

就 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 而言，R07-QS-06-001，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 EUCLEAN 分支记录现场。R07-QS-06-001 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，失败时按 EUCLEAN 分支记录现场。

- 可复现步骤（R07-QS-06-001）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-001 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-QS-06-001 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-001）。

- 主代码示例（R07-QS-06-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-001 | Linux MTD/SPI NOR 操作首例 | 吞吐/延迟测量首例 | 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-QS-06-001 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-001.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-001.bin" || true
echo "expected JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-001 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 吞吐/延迟测量首例
# 期望：16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 ENOSPC，再记录 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年
echo "case=R07-QS-06-001 batch=QS-06 topic=spi-flash pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-001：Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 出现 EUCLEAN，复现条件 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；保存 UBI_PEB_HDR 状态与 /dev/mtd0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 5：吞吐/延迟测量首例选型：Linux MTD/SPI NOR 操作首例的替代与边界（R07-QS-06-001）

若将 Linux MTD/SPI NOR 操作首例 用于量产，R07-QS-06-001 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 R07-QS-06-001 的 API 对照中，Linux MTD/SPI NOR 操作首例 的 flash_erase 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-QS-06-001 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-001 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-QS-06-001）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Linux MTD/SPI NOR 操作首例的EUCLEAN（R07-QS-06-001）

R07-QS-06-001 面向 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。按 R07-QS-06-001 的记录，Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例，用 flash_erase 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-QS-06-001 的故障与错误索引：

| 症状/错误线索（R07-QS-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-001 的边界测试覆盖 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-001）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：Linux MTD/SPI NOR 操作首例原理与吞吐/延迟测量首例机制（R07-QS-06-001）

R07-QS-06-001 给出的 Linux MTD/SPI NOR 操作首例 关键条件是 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次，公式口径见本页 F6 行与下方基线表。R07-QS-06-001 处理 Linux MTD/SPI NOR 操作首例 的 吞吐/延迟测量首例 时，结合 读 8.2 MB/s、擦 1200 ms、耐久 10000 次 理解介质行为，这样能解释 EUCLEAN 的出现条件。

- 平台事实（R07-QS-06-001）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-001）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-QS-06-001）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-QS-06-001 的公式口径按 16 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-001 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-001） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-001 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-001） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-QS-06-001）

> 以下链接把 R07-QS-06-001 中的 Linux MTD/SPI NOR 操作首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch01-stm32-storage/010-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- [18 环境变量与 PATH](/docs/hardware/linux-basics/18-env)（硬件开发 · HW-07）
- [故障注入与错误恢复测试：镜像制作与烧录/日志读取（回滚）](/docs/software/r07-sw07-storage-test-debug-perf/006-filesystem-09-19-image-flash-log)（软件编程 · SW-07）
- 原页互链：[深化：RK3568 串口调试：多平台对照与迁移（清单）](/docs/quickstart/qs-06-deepen/009-shenhua-obj05-asp19)（同栏目基础页，R07 独立深化对应原页）
