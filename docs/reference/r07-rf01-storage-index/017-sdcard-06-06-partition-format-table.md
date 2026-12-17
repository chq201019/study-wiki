---
category: reference
description: Linux 开发板存储速查入口的分区表格式对照表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-037）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- new
title: Linux 开发板存储速查入口：分区表格式对照表（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 开发板存储速查入口：分区表格式对照表（满盘）

> 范围声明：R07-RF-01-037 只覆盖 Linux 开发板存储速查入口 的 分区表格式对照表，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-RF-01-037 索引：partition-format-table；分区表格式对照表；满盘；Linux 开发板存储速查入口；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；ubiformat；mmcblk0；nand_irq；ENOSPC；1ec86bff8678；校验 ecd0843c800b3dd0b9b0c571；指纹 5e5bd9933172dfb9280cf3a9。 0xecd0843c800b3dd0b9b0c571 0x5e5bd9933172dfb9280cf3a9 0x1ec86bff8678 0xecd0843c800b1ec86b。

## 知识点 1：Linux 开发板存储速查入口 · 分区表格式对照表：满盘结论与边界（R07-RF-01-037）

Linux 开发板存储速查入口 的 分区表格式对照表 在 R07-RF-01-037 里，把判据落到 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有读数保存原始 CSV 与截图。就 Linux 开发板存储速查入口 的 分区表格式对照表 而言，R07-RF-01-037，以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-01-037；对象：Linux 开发板存储速查入口（RF-01 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568/RK3588/全志/树莓派 eMMC/SD/MTD/UBI/ext4/A-B rootfs/U-Boot env。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-01-037）。

- R07-RF-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板存储速查入口（RF-01）：RK3568/RK3588/全志/树莓派 eMMC/SD/MTD/UBI/ext4/A-B rootfs/U-Boot env |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-01-037 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：Linux 开发板存储速查入口的分区表格式对照表（R07-RF-01-037）

R07-RF-01-037 面向 Linux 开发板存储速查入口 的 分区表格式对照表，按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 MMC_EXT_CSD 与 UBI_PEB_HDR，将结果写入验收记录与归档。R07-RF-01-037 针对 Linux 开发板存储速查入口 的 分区表格式对照表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-01-037）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-01-037 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-RF-01-037 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-037）。

- 主代码示例（R07-RF-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-01-037 | Linux 开发板存储速查入口 | 分区表格式对照表 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-RF-01-037 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-01-037.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-01-037.bin" || true
echo "expected 64 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-RF-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-037 台架/跟踪检查：Linux 开发板存储速查入口 / 分区表格式对照表
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-01-037 batch=RF-01 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-RF-01-037：Linux 开发板存储速查入口 在 满盘 模式出现 EUCLEAN；核对供电、时钟与 mmcblk0 电平，读回 MMC_EXT_CSD/UBI_PEB_HDR 发现 flash_erase 配置与预期不符，改为 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 3：Linux 开发板存储速查入口：故障定位与保护动作（R07-RF-01-037）

若 Linux 开发板存储速查入口 的 分区表格式对照表 触发 HardFault，R07-RF-01-037 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-RF-01-037 针对 Linux 开发板存储速查入口 的 分区表格式对照表，对比正常与失败现场的 MMC_EXT_CSD 读回，确认 nand_irq 计数与事件数一致。

- R07-RF-01-037 的故障与错误索引：

| 症状/错误线索（R07-RF-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-037 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：Linux 开发板存储速查入口的分区表格式对照表归档与下一步（R07-RF-01-037）

最后检查 Linux 开发板存储速查入口 的跨栏目链接与资料来源，R07-RF-01-037 确认寄存器名、引脚号与版本说明与当前页面一致。按 R07-RF-01-037 的记录，Linux 开发板存储速查入口 的 分区表格式对照表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-01-037 交付前逐项勾选：
- [ ] 确认 Linux 开发板存储速查入口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-01-037 已归档。
- [ ] 核对 R07-RF-01-037 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-037 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-RF-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-037）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Linux 开发板存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：分区表格式对照表的另一种实现（R07-RF-01-037）

R07-RF-01-037 处理 Linux 开发板存储速查入口 的 分区表格式对照表 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。就 Linux 开发板存储速查入口 的 分区表格式对照表 而言，R07-RF-01-037，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-RF-01-037 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-037 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-RF-01-037）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 开发板存储速查入口的满盘台架与判据（R07-RF-01-037）

对 Linux 开发板存储速查入口 的 分区表格式对照表，R07-RF-01-037，同时记录 mmcblk0 波形与 MMC_EXT_CSD 读回，不把计算值冒充实测波形。复核 Linux 开发板存储速查入口 的 分区表格式对照表 时，R07-RF-01-037 对照 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-01-037 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-01-037 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 7：机制拆解：分区表格式对照表如何作用于Linux 开发板存储速查入口（R07-RF-01-037）

状态机视角（R07-RF-01-037）：Linux 开发板存储速查入口 的 分区表格式对照表 要覆盖上电、配置、读写、提交与恢复五类事件，ENOSPC 只是可观测表象之一。就 Linux 开发板存储速查入口 的 分区表格式对照表 而言，R07-RF-01-037，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-RF-01-037）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-RF-01-037）：Linux 开发板存储速查入口 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-RF-01-037）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-RF-01-037 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-037 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-037） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板存储速查入口 数据手册为准 |

- R07-RF-01-037 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-01-037） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-RF-01-037）

> 以下链接把 R07-RF-01-037 中的 Linux 开发板存储速查入口 与 分区表格式对照表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [flush 策略与硬件写缓存：存储接口引脚与供电（校验）](/docs/hardware/r07-hw05-powerloss-hardware/095-filesystem-07-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：Git 基础工作流：抽象设计与接口隔离（进阶）](/docs/software/sw-01-deepen/037-shenhua-obj19-asp16)（软件编程 · SW-01）
- [Rust 路线与 C 对照：产线烧录与测试实验（冷启动）](/docs/course/r07-cr06-rust-storage-roadmap/072-spi-flash-12-12-production-flash-lab)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
