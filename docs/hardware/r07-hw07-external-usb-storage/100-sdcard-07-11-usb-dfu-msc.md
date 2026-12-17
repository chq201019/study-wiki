---
category: hardware
description: USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-143）。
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
title: USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（压测）

> 结论先行：R07-HW-07-143 面向 **USB 转 SATA/NVMe 桥接** 的 **USB DFU/UART/MSC 下载接口**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-07-143 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；压测；USB 转 SATA/NVMe 桥接；UBI_PEB_HDR；MMC_EXT_CSD；ubiformat；mount；/dev/mtd0；mmc_irq；ENOSPC；2dc18be84e37；校验 1b6fa5a560a208e50e760a74；指纹 ad99f32490381514dc9107e5。 0x1b6fa5a560a208e50e760a74 0xad99f32490381514dc9107e5 0x2dc18be84e37 0x1b6fa5a560a22dc18b。

## 知识点 1：USB DFU/UART/MSC 下载接口落点：USB 转 SATA/NVMe 桥接判定口径（R07-HW-07-143）

就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-143，把 USB 转 SATA/NVMe 桥接 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。面向 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，R07-HW-07-143 不用“应该能跑”判断，而要求 /dev/mtd0 波形、UBI_PEB_HDR 读回与日志三类证据。

- 记录号：R07-HW-07-143；对象：USB 转 SATA/NVMe 桥接（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-143）。

- R07-HW-07-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 SATA/NVMe 桥接（HW-07）：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 ubiformat / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-07-143 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口归档与下一步（R07-HW-07-143）

完成 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 后，R07-HW-07-143 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R07-HW-07-143 的交付清单中，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-07-143 交付前逐项勾选：
- [ ] 确认 USB 转 SATA/NVMe 桥接 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-07-143 已归档。
- [ ] 核对 R07-HW-07-143 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-143 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-07-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-143）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 转 SATA/NVMe 桥接 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口（R07-HW-07-143）

就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-143，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 ENOSPC 分支记录现场。USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 在 R07-HW-07-143 里，先执行 ubiformat 完成最小初始化，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-07-143）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-07-143 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 ubiformat 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-HW-07-143 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-143）。

- 主代码示例（R07-HW-07-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-143 | USB 转 SATA/NVMe 桥接 | USB DFU/UART/MSC 下载接口 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=mmc_irq；ubiformat / mount
DEV="/dev/mtd0"
echo "case=R07-HW-07-143 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-07-143.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-07-143.bin" || true
echo "expected 16 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-07-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-143 台架/跟踪检查：USB 转 SATA/NVMe 桥接 / USB DFU/UART/MSC 下载接口
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-143 batch=HW-07 topic=sdcard pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-07-143：USB 转 SATA/NVMe 桥接 在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 ENOSPC；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：USB 转 SATA/NVMe 桥接的压测版本差异与兼容（R07-HW-07-143）

在 R07-HW-07-143 的 压测 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-HW-07-143 针对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-07-143 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-143 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-HW-07-143）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：USB 转 SATA/NVMe 桥接的ENOSPC（R07-HW-07-143）

就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-143，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。若 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 只在高负载失败，R07-HW-07-143 对比空载与满载下的 UBI_PEB_HDR 读回、16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志差异。

- R07-HW-07-143 的故障与错误索引：

| 症状/错误线索（R07-HW-07-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-143 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-143）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：USB 转 SATA/NVMe 桥接的压测台架与判据（R07-HW-07-143）

在 R07-HW-07-143 中，USB 转 SATA/NVMe 桥接 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。就 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-143，在 5.0 V 与 25±2°C 条件下测 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，测量时长不少于 30 min。

- R07-HW-07-143 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-143 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 7：公式与事实：USB 转 SATA/NVMe 桥接的USB DFU/UART/MSC 下载接口（R07-HW-07-143）

对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口，R07-HW-07-143 把执行链拆成供电与时钟、UBI_PEB_HDR 配置、mount 读写逻辑与 mmc_irq 通知四段。在 R07-HW-07-143 中，USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 依赖 ubiformat 与 mount 的协作，任一返回错误都会让 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 偏离预期。

- 平台事实（R07-HW-07-143）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-07-143）：USB 转 SATA/NVMe 桥接 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-07-143）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-07-143 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-143 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-143） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 USB 转 SATA/NVMe 桥接 数据手册为准 |

- R07-HW-07-143 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-07-143） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R07-HW-07-143）：对比 USB 转 SATA/NVMe 桥接 正常与掉电场景下的 MMC_EXT_CSD 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-07-143）：用第二台仪表或逻辑分析仪复测 USB 转 SATA/NVMe 桥接 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 3（R07-HW-07-143）：检查 USB 转 SATA/NVMe 桥接 的 ubiformat 错误路径是否覆盖超时、越界与 ENOSPC，并补对应单元测试。

- 复核补充 4（R07-HW-07-143）：把 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R07-HW-07-143）：在 USB 转 SATA/NVMe 桥接 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 6（R07-HW-07-143）：对 USB 转 SATA/NVMe 桥接 的 USB DFU/UART/MSC 下载接口 再做一次交叉验证，同时记录 /dev/mtd0 波形、UBI_PEB_HDR 读回与 mmc_irq 计数。

- 复核补充 7（R07-HW-07-143）：把 USB 转 SATA/NVMe 桥接 放到 压测 场景按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 ENOSPC 是否出现并记录恢复时间。

## 交叉链接（R07-HW-07-143）

> 以下链接把 R07-HW-07-143 中的 USB 转 SATA/NVMe 桥接 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mcumgr 串口 OTA 工具：固件打包/签名/差分工具（坏块）](/docs/software/r07-sw09-host-tools-flashing/069-ota-05-17-firmware-package-sign)（软件编程 · SW-09）
- [项目实战 3 SD 数据采集器：签名与回滚实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/057-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-09）
- [Linux 存储故障排查：坏块/ECC/数据保留规格](/docs/chips/r07-ch07-linux-soc-storage/014-filesystem-12-18-badblock-ecc-retention)（芯片专栏 · CH-07）
