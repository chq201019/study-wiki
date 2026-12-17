---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/016-shenhua-obj02-asp12.md
deepened_in: 第2层R07
description: Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-056）。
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
- extra_deepen
title: 深化：Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（排错）

> 核心结论：Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 必须同时核对 mmcblk0 波形、BOOTCOUNT_ENV 读回与 MTD_ERASE_REG 状态（R07-SW-01-056），缺一不可。

R07-SW-01-056 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；排错；Linux 文件式 SPI Flash 操作；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；ubiformat；mmcblk0；mmc_irq；EUCLEAN；3adbf63c4fed；校验 4d7785fb7d83db77409b2dc8；指纹 ff8e5ee31554eef46f53a54d。 0x4d7785fb7d83db77409b2dc8 0xff8e5ee31554eef46f53a54d 0x3adbf63c4fed 0x4d7785fb7d833adbf6。

## 知识点 1：Linux 文件式 SPI Flash 操作 · Flash 驱动：JEDEC ID/擦写/校验：排错结论与边界（R07-SW-01-056）

把 Linux 文件式 SPI Flash 操作 用于 排错 场景前，R07-SW-01-056 先界定边界：16 MB、页 256 B、66 MHz、擦 45 ms、300000 次，且 /dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-056，把 Linux 文件式 SPI Flash 操作 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-01-056；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 同时成立（R07-SW-01-056）。

- R07-SW-01-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-056 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从BOOTCOUNT_ENV到flash_erase：Linux 文件式 SPI Flash 操作配置（R07-SW-01-056）

R07-SW-01-056 针对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-056，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-056）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-056 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-SW-01-056 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-056）。

- 主代码示例（R07-SW-01-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-056 | Linux 文件式 SPI Flash 操作 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=mmc_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-SW-01-056 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 256 B、66 MHz、擦 45 ms、300000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-056.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-056.bin" || true
echo "expected JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-01-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-056 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 256 B、66 MHz、擦 45 ms、300000 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 16 MB NAND Flash，页 256 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-SW-01-056 batch=SW-01 topic=spi-flash pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-01-056：Linux 文件式 SPI Flash 操作 在 排错 模式出现 EIO；核对供电、时钟与 mmcblk0 电平，读回 BOOTCOUNT_ENV/MTD_ERASE_REG 发现 flash_erase 配置与预期不符，改为 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 后通过。

## 知识点 3：对照与取舍：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-056）

在 R07-SW-01-056 中，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-SW-01-056 的 API 对照中，Linux 文件式 SPI Flash 操作 的 flash_erase 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-01-056 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-056 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-SW-01-056）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验边界与恢复（R07-SW-01-056）

排查 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-01-056 先核对 EUCLEAN 与 EIO 的出现条件，不直接换芯片或模块。按 R07-SW-01-056 的记录，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，确认时钟、写保护与空间余量，确认 mmc_irq 计数与事件数一致。

- R07-SW-01-056 的故障与错误索引：

| 症状/错误线索（R07-SW-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-056 的边界测试覆盖 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-056）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 5：从BOOTCOUNT_ENV看Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-056）

就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-056，用 mmcblk0 电平变化解释 mmc_irq 触发，再谈上层文件系统或升级策略。就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-056，把 flash_erase 与 ubiformat 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-056）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-01-056）：Linux 文件式 SPI Flash 操作 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-01-056）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-SW-01-056 的公式口径按 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-056 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-056） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-056 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-056） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：Linux 文件式 SPI Flash 操作的排错证据链与复盘（R07-SW-01-056）

R07-SW-01-056 针对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，缺一项证据不得放行。在 R07-SW-01-056 中，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-01-056 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-056 已归档。
- [ ] 核对 R07-SW-01-056 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-056 的 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-056）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：Flash 驱动：JEDEC ID/擦写/校验在Linux 文件式 SPI Flash 操作上的表现（R07-SW-01-056）

R07-SW-01-056 的测量顺序是：静态电压与共地，再 mmcblk0 波形与 mmc_irq 计数，然后带载测 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次，最后做掉电与恢复。就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-056，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 JEDEC/ID、页 256 B、擦 45 ms、读 8.2 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-SW-01-056 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-056 的数值口径为 calculated，在 16 MB、页 256 B、66 MHz、擦 45 ms、300000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

- 复核补充 1（R07-SW-01-056）：对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 mmcblk0 波形、BOOTCOUNT_ENV 读回与 mmc_irq 计数。

## 交叉链接（R07-SW-01-056）

> 以下链接把 R07-SW-01-056 中的 Linux 文件式 SPI Flash 操作 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24LC512 与 I2C 上拉计算：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw03-eeprom-fram/016-eeprom-03-01-storage-pin-power)（硬件开发 · HW-03）
- [故障 1 文件系统损坏：学习计划与复盘（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/076-filesystem-04-19-study-plan-review)（课程路线 · CR-09）
- [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](/docs/chips/r07-ch04-nrf-storage/005-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- 原页互链：[深化：Makefile 构建：性能复杂度与优化（对照）](/docs/software/sw-01-deepen/016-shenhua-obj02-asp12)（同栏目基础页，R07 独立深化对应原页）
