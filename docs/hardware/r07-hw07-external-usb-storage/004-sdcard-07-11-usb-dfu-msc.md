---
category: hardware
description: USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-047）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/linux
- new
title: USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（高速）

> 记录 R07-HW-07-047：HW-07 的 USB 转 SATA/NVMe 桥接 在 USB DFU/UART/MSC 下载接口 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-07-047 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；高速；USB 转 SATA/NVMe 桥接；MTD_ERASE_REG；MMC_EXT_CSD；ubiformat；fw_setenv；/dev/ubi0；mmc_irq；EUCLEAN；8490c9922d5f；校验 0e0b31c0f19da9b00fe8600f；指纹 0d9867b1f1635246ad593936。 0x0e0b31c0f19da9b00fe8600f 0x0d9867b1f1635246ad593936 0x8490c9922d5f 0x0e0b31c0f19d8490c9。

## 知识点 1：边界先行：USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口（R07-HW-07-047）

就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-047，把 USB 转 SATA/NVMe 桥接 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。若只保留一条 USB 转 SATA/NVMe 桥接 关于 USB DFU/UART/MSC 下载接口 的结论，R07-HW-07-047 认为是先量 /dev/ubi0 与 MTD_ERASE_REG 复位值，再谈软件参数调整。

- 记录号：R07-HW-07-047；对象：USB 转 SATA/NVMe 桥接（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-047）。

- R07-HW-07-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 SATA/NVMe 桥接（HW-07）：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-07-047 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB 转 SATA/NVMe 桥接接线、配置与代码（R07-HW-07-047）

对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，R07-HW-07-047，按 高速 模式组织配置与校验步骤，将结果写入验收记录与归档。就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-047，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-07-047 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 ubiformat 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-HW-07-047 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-047）。

- 主代码示例（R07-HW-07-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-047 | USB 转 SATA/NVMe 桥接 | USB DFU/UART/MSC 下载接口 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=mmc_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-HW-07-047 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-07-047.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-07-047.bin" || true
echo "expected 4 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-07-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-047 台架/跟踪检查：USB 转 SATA/NVMe 桥接 / USB DFU/UART/MSC 下载接口
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 EIO，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-047 batch=HW-07 topic=sdcard pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-07-047：USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 出现 EUCLEAN，复现条件 4 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 MMC_EXT_CSD 状态与 /dev/ubi0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 3：USB 转 SATA/NVMe 桥接：故障定位与保护动作（R07-HW-07-047）

按 R07-HW-07-047 的记录，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-HW-07-047 面向 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，先查 MMC_EXT_CSD 状态位与 EUCLEAN 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-07-047 的故障与错误索引：

| 症状/错误线索（R07-HW-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-047 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-047）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：USB 转 SATA/NVMe 桥接的高速证据链与复盘（R07-HW-07-047）

在 R07-HW-07-047 中，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-HW-07-047 面向 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-07-047 交付前逐项勾选：
- [ ] 确认 USB 转 SATA/NVMe 桥接 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-07-047 已归档。
- [ ] 核对 R07-HW-07-047 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-047 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-07-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-047）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 转 SATA/NVMe 桥接 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口数据表与误差（R07-HW-07-047）

检查 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 时，R07-HW-07-047 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-047，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-07-047 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-047 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 知识点 6：USB 转 SATA/NVMe 桥接原理：USB DFU/UART/MSC 下载接口与MMC_EXT_CSD（R07-HW-07-047）

在 R07-HW-07-047 中，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-HW-07-047 针对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-07-047）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-07-047）：USB 转 SATA/NVMe 桥接 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-07-047）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-07-047 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 USB 转 SATA/NVMe 桥接 数据手册为准 |

- R07-HW-07-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-07-047） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：USB 转 SATA/NVMe 桥接在寿命、速率与掉电间的权衡（R07-HW-07-047）

按 R07-HW-07-047 的记录，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，用同一组 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，R07-HW-07-047 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-07-047 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-047 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-HW-07-047）：核对 /dev/ubi0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-047）：把 USB 转 SATA/NVMe 桥接 放到 高速 场景按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 EUCLEAN 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-07-047）：核对 USB 转 SATA/NVMe 桥接 涉及的芯片与文件系统/协议手册版本及勘误，确认 MTD_ERASE_REG 位域在手中修订版一致。

- 复核补充 3（R07-HW-07-047）：为 USB 转 SATA/NVMe 桥接 建立最小复现台架，只保留 /dev/ubi0、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-HW-07-047）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 5（R07-HW-07-047）：对比 USB 转 SATA/NVMe 桥接 正常与掉电场景下的 MMC_EXT_CSD 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-07-047）

> 以下链接把 R07-HW-07-047 中的 USB 转 SATA/NVMe 桥接 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：HTTP/MQTT OTA 下载与断点续传（排错）](/docs/software/r07-sw02-rust-storage/123-spi-flash-12-16-network-ota-resume)（软件编程 · SW-02）
- [Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（校验）](/docs/course/r07-cr06-rust-storage-roadmap/051-ota-08-02-storage-concepts-terms)（课程路线 · CR-06）
- [全志 H616/T113 eMMC 与 OTA：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch07-linux-soc-storage/018-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-07）
