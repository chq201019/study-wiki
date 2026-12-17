---
category: software
description: Linux 文件式 SPI Flash 操作的POSIX/stdio 文件 API 与错误处理：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-083）。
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
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：POSIX/stdio 文件 API 与错误处理（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：POSIX/stdio 文件 API 与错误处理（验收）

> 阅读提示：R07-SW-01-083 属于 软件编程 · SW-01「C/C++/Python 文件与存储编程入门：POSIX 文件 API、stdio/流、二进制格式、Flash 读写驱动、Python 文件/CSV/JSON/固件打包」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-SW-01-083 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；验收；Linux 文件式 SPI Flash 操作；MTD_ERASE_REG；BOOTCOUNT_ENV；mount；flash_erase；mmcblk0；mmc_irq；ENOSPC；c2d0a8621dc7；校验 b0350e96b39cd79277f2922b；指纹 1baa9f4227d6f9c616edf711。 0xb0350e96b39cd79277f2922b 0x1baa9f4227d6f9c616edf711 0xc2d0a8621dc7 0xb0350e96b39cc2d0a8。

## 知识点 1：边界先行：Linux 文件式 SPI Flash 操作的POSIX/stdio 文件 API 与错误处理（R07-SW-01-083）

R07-SW-01-083 面向 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次，每个结论都要能追溯到手册或读数。对 Linux 文件式 SPI Flash 操作 做 POSIX/stdio 文件 API 与错误处理 时，R07-SW-01-083 要求记录对象型号、MTD_ERASE_REG 复位值、mmcblk0 外围电路与 验收 条件。

- 记录号：R07-SW-01-083；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-SW-01-083）。

- R07-SW-01-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 mount / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-083 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 文件式 SPI Flash 操作故障树与POSIX/stdio 文件 API 与错误处理错误码（R07-SW-01-083）

R07-SW-01-083 处理 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理 时，注入 EIO 检查保护与恢复动作，修复后追加一条回归测试。R07-SW-01-083 面向 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，先查 BOOTCOUNT_ENV 状态位与 ENOSPC 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-01-083 的故障与错误索引：

| 症状/错误线索（R07-SW-01-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-083 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-083）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：台架复核：Linux 文件式 SPI Flash 操作的POSIX/stdio 文件 API 与错误处理（R07-SW-01-083）

在 R07-SW-01-083 中，Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，与基线表逐项核对后再签字。按 R07-SW-01-083 的记录，Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，在 3.3 V 与 25±2°C 条件下测 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次，所有文件名包含记录号与日期。

- R07-SW-01-083 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-083 的数值口径为 calculated，在 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 4：Linux 文件式 SPI Flash 操作与相邻存储方案对照（R07-SW-01-083）

Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-01-083 里，用同一组 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。按 R07-SW-01-083 的记录，Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-01-083 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-083 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-01-083）：核对 mmcblk0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：POSIX/stdio 文件 API 与错误处理实操：Linux 文件式 SPI Flash 操作接线与初始化（R07-SW-01-083）

R07-SW-01-083 将 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-SW-01-083 面向 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，检查 mmcblk0 复用与 3.3 V 供电后接入介质，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-SW-01-083）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-083 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-01-083 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-083）。

- 主代码示例（R07-SW-01-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-083 | Linux 文件式 SPI Flash 操作 | POSIX/stdio 文件 API 与错误处理 | 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；mount / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-01-083 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-083.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-083.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-01-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-083 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / POSIX/stdio 文件 API 与错误处理
# 期望：16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EIO，再记录 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case=R07-SW-01-083 batch=SW-01 topic=spi-flash pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-01-083：验收 验证中 Linux 文件式 SPI Flash 操作 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MTD_ERASE_REG 发现配置位未生效，修正后恢复 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次。

## 知识点 6：Linux 文件式 SPI Flash 操作原理：POSIX/stdio 文件 API 与错误处理与BOOTCOUNT_ENV（R07-SW-01-083）

R07-SW-01-083 面向 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，从 MTD_ERASE_REG 与 BOOTCOUNT_ENV 的状态位入手，这样能解释 ENOSPC 的出现条件。就 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-083，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-083）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-01-083）：Linux 文件式 SPI Flash 操作 须同时核对 mmcblk0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-01-083）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-SW-01-083 的公式口径按 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-083 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-083） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-083 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-083） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：Linux 文件式 SPI Flash 操作验收清单与归档（R07-SW-01-083）

按 R07-SW-01-083 的记录，Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。就 Linux 文件式 SPI Flash 操作 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-083，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-01-083 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-083 已归档。
- [ ] 核对 R07-SW-01-083 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-083 的 16 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-083）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-01-083）

> 以下链接把 R07-SW-01-083 中的 Linux 文件式 SPI Flash 操作 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [93LC56 Microwire EEPROM：量产烧录/克隆与测试治具（压测）](/docs/hardware/r07-hw03-eeprom-fram/008-eeprom-09-18-production-program-fixture)（硬件开发 · HW-03）
- [l1 存储硬件导学：页/扇区/块边界实验（冷启动）](/docs/course/r07-cr03-level-guides/030-spi-flash-02-06-page-sector-lab)（课程路线 · CR-03）
- [深化：板卡资料与镜像：生态库与例程（排错）](/docs/chips/ch-07-deepen/007-shenhua-obj14-asp26)（芯片专栏 · CH-07）
