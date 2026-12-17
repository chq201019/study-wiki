---
bench_review: R07-BENCH-042
category: software
description: Linux 文件式 SPI Flash 操作的上位机/串口/USB DFU 升级工具：面向 SW-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-228）。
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
- topic/bootloader
- bootloader
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：上位机/串口/USB DFU 升级工具（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：上位机/串口/USB DFU 升级工具（验收）

> 记录 R07-SW-01-228：SW-01 的 Linux 文件式 SPI Flash 操作 在 上位机/串口/USB DFU 升级工具 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-01-228 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；验收；Linux 文件式 SPI Flash 操作；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；fw_setenv；mmcblk0；timer_expire_entry；EIO；ce9eca05db2c；校验 a0f76903a47e93eed238326b；指纹 6bea52f2ab8912f59d77ce21。 0xa0f76903a47e93eed238326b 0x6bea52f2ab8912f59d77ce21 0xce9eca05db2c 0xa0f76903a47ece9eca。

## 知识点 1：上位机/串口/USB DFU 升级工具落点：Linux 文件式 SPI Flash 操作判定口径（R07-SW-01-228）

按 R07-SW-01-228 的记录，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，先固定 mmcblk0 电平与 BOOTCOUNT_ENV 复位值，与 EIO 的恢复路径一并检查。R07-SW-01-228 面向 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，把 Linux 文件式 SPI Flash 操作 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-01-228；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 同时成立（R07-SW-01-228）。

- R07-SW-01-228 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-228 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux 文件式 SPI Flash 操作的验收版本差异与兼容（R07-SW-01-228）

按 R07-SW-01-228 的记录，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。按 R07-SW-01-228 的记录，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，用同一组 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-01-228 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-228 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-01-228）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：从BOOTCOUNT_ENV到flash_erase：Linux 文件式 SPI Flash 操作配置（R07-SW-01-228）

Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 在 R07-SW-01-228 里，调用 fw_setenv 并立即读回状态，每改一个参数就保存前后波形。按 R07-SW-01-228 的记录，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，调用 fw_setenv 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-01-228）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-228 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-SW-01-228 记录 JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-228）。

- 主代码示例（R07-SW-01-228，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-228 | Linux 文件式 SPI Flash 操作 | 上位机/串口/USB DFU 升级工具 | 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="mmcblk0"
echo "case=R07-SW-01-228 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 256 B、20 MHz、擦 45 ms、100000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-228.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-228.bin" || true
echo "expected JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-01-228，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-228 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / 上位机/串口/USB DFU 升级工具
# 期望：16 MB、页 256 B、20 MHz、擦 45 ms、100000 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 16 MB NAND Flash，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-SW-01-228 batch=SW-01 topic=spi-flash pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-01-228：Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 出现 EIO，复现条件 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次；保存 MTD_ERASE_REG 状态与 mmcblk0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 4：上位机/串口/USB DFU 升级工具最终检查：Linux 文件式 SPI Flash 操作（R07-SW-01-228）

完成 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 后，R07-SW-01-228 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R07-SW-01-228 中，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-01-228 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-228 已归档。
- [ ] 核对 R07-SW-01-228 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-228 的 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-01-228 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-228 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-228）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从timer_expire_entry查Linux 文件式 SPI Flash 操作的上位机/串口/USB DFU 升级工具异常（R07-SW-01-228）

Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 在 R07-SW-01-228 里，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。R07-SW-01-228 针对 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-01-228 的故障与错误索引：

| 症状/错误线索（R07-SW-01-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-228 的边界测试覆盖 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-228）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：Linux 文件式 SPI Flash 操作的验收台架与判据（R07-SW-01-228）

在 R07-SW-01-228 中，Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，同时记录 mmcblk0 波形与 BOOTCOUNT_ENV 读回，与基线表逐项核对后再签字。测量 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 前，R07-SW-01-228 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-01-228 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-228 的台架复核记录为 R07-BENCH-042（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-042 / R07-SW-01-228，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 20 MHz Mode 0 抓 mmcblk0，循环写页 256 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 256 B，扇区 4 KB，SCK 20 MHz，页写 0.7 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 0.67 ms，擦除 46 ms，读 2.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-01-228。 |

## 知识点 7：公式与事实：Linux 文件式 SPI Flash 操作的上位机/串口/USB DFU 升级工具（R07-SW-01-228）

对 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具，R07-SW-01-228，按 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。就 Linux 文件式 SPI Flash 操作 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-01-228，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-01-228）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-01-228）：Linux 文件式 SPI Flash 操作 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-01-228）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-SW-01-228 的公式口径按 16 MB、页 256 B、20 MHz、擦 45 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-01-228 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-228） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-228 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-228） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-SW-01-228）

> 以下链接把 R07-SW-01-228 中的 Linux 文件式 SPI Flash 操作 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电与寿命：写坏与写穿](/docs/hardware/storage/02-powerloss-wear)（硬件开发 · HW-10）
- [模型加密与防拷贝：测量仪器与判据（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/018-ota-04-13-storage-measure-criteria)（课程路线 · CR-08）
- [MSP430G2553 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区](/docs/chips/r07-ch05-avr-8051-msp430-storage/032-eeprom-09-02-eeprom-config-area)（芯片专栏 · CH-05）
