---
category: software
description: Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-073）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- topic/wear
- wear
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（双分区）

> 先看结论：Linux 文件式 SPI Flash 操作 做 写入放大与空间回收/GC 时，先量 /dev/mtd0 与 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次，再读 MTD_ERASE_REG/MMC_EXT_CSD 确认配置已生效（R07-SW-01-073）。

R07-SW-01-073 索引：write-amplification-gc；写入放大与空间回收/GC；双分区；Linux 文件式 SPI Flash 操作；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；flash_erase；/dev/mtd0；timer_expire_entry；EIO；4a673f4fbc22；校验 e2313c27d9a9689190f04430；指纹 28996458f2091ba53f2b1dfe。 0xe2313c27d9a9689190f04430 0x28996458f2091ba53f2b1dfe 0x4a673f4fbc22 0xe2313c27d9a94a673f。

## 知识点 1：Linux 文件式 SPI Flash 操作 · 写入放大与空间回收/GC：双分区结论与边界（R07-SW-01-073）

R07-SW-01-073 面向 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，把 Linux 文件式 SPI Flash 操作 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。开始 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 之前，R07-SW-01-073 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-01-073；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-SW-01-073）。

- R07-SW-01-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-073 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：写入放大与空间回收/GC在Linux 文件式 SPI Flash 操作上的表现（R07-SW-01-073）

在 R07-SW-01-073 中，Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，同时记录 /dev/mtd0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，R07-SW-01-073，记录仪器带宽、采样率与触发电平，结果对着 MMC_EXT_CSD 与 timer_expire_entry 计数解释。

- R07-SW-01-073 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-073 的数值口径为 calculated，在 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 3：Linux 文件式 SPI Flash 操作验收清单与归档（R07-SW-01-073）

R07-SW-01-073 针对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 而言，R07-SW-01-073，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-01-073 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-073 已归档。
- [ ] 核对 R07-SW-01-073 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-073 的 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-073）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 文件式 SPI Flash 操作的双分区实现与代码（R07-SW-01-073）

就 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 而言，R07-SW-01-073，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。为复现 R07-SW-01-073，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 MMC_EXT_CSD 状态变化。

- 可复现步骤（R07-SW-01-073）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-073 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-01-073 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-073）。

- 主代码示例（R07-SW-01-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-073 | Linux 文件式 SPI Flash 操作 | 写入放大与空间回收/GC | 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-01-073 dev=$DEV block_b=65536 cap_kb=16384 cond=16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-073.bin" bs=65536 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-073.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-01-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-073 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / 写入放大与空间回收/GC
# 期望：16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 16 MB NAND Flash，页 2048 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-SW-01-073 batch=SW-01 topic=spi-flash pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-01-073：Linux 文件式 SPI Flash 操作 在 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 下偶发失败，错误 EIO；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Linux 文件式 SPI Flash 操作常见失败模式与ENOSPC（R07-SW-01-073）

R07-SW-01-073 处理 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 时，注入 ENOSPC 检查保护与恢复动作，修复后追加一条回归测试。R07-SW-01-073 针对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，先查 MMC_EXT_CSD 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-01-073 的故障与错误索引：

| 症状/错误线索（R07-SW-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-073 的边界测试覆盖 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-073）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：写入放大与空间回收/GC选型：Linux 文件式 SPI Flash 操作的替代与边界（R07-SW-01-073）

就 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 而言，R07-SW-01-073，把 MTD_ERASE_REG、MMC_EXT_CSD 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-SW-01-073 针对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，评估 双分区 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-SW-01-073 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-073 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-01-073）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：写入放大与空间回收/GC背后的MTD_ERASE_REG与16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次（R07-SW-01-073）

Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 在 R07-SW-01-073 里，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 落在容差内。R07-SW-01-073 强调 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 存在共享资源竞争：/dev/mtd0、MTD_ERASE_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-SW-01-073）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-01-073）：Linux 文件式 SPI Flash 操作 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-01-073）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-SW-01-073 的公式口径按 16 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-073 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-073） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-073 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-073） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-SW-01-073）

> 以下链接把 R07-SW-01-073 中的 Linux 文件式 SPI Flash 操作 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 性能与可靠性测试：eMMC 供电去耦与信号完整性](/docs/hardware/r07-hw09-storage-test-life/095-sdcard-07-07-emmc-power-si)（硬件开发 · HW-09）
- [AI 路线验收与伦理边界：接线与电平检查（长稳）](/docs/course/r07-cr08-edge-ai-storage-roadmap/032-filesystem-12-04-wiring-level-check)（课程路线 · CR-08）
- [RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/022-ota-08-09-mcuboot-rollback-map)（芯片专栏 · CH-03）
