---
category: hardware
description: USB 转 SATA/NVMe 桥接的掉电检测与超级电容/备份电源：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-090）。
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
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/linux
- new
title: USB 转 SATA/NVMe 桥接：掉电检测与超级电容/备份电源
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB 转 SATA/NVMe 桥接：掉电检测与超级电容/备份电源

> 核心结论：USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 必须同时核对 mmcblk0 波形、MMC_EXT_CSD 读回与 BOOTCOUNT_ENV 状态（R07-HW-07-090），缺一不可。

R07-HW-07-090 索引：brownout-supercap；掉电检测与超级电容/备份电源；基础；USB 转 SATA/NVMe 桥接；MMC_EXT_CSD；BOOTCOUNT_ENV；mount；ubiformat；mmcblk0；timer_expire_entry；EIO；b83e4122cca0；校验 66580feaa60ed3e5ca65df40；指纹 63bf2cc342019f8dd750386c。 0x66580feaa60ed3e5ca65df40 0x63bf2cc342019f8dd750386c 0xb83e4122cca0 0x66580feaa60eb83e41。

## 知识点 1：USB 转 SATA/NVMe 桥接 · 掉电检测与超级电容/备份电源：基础结论与边界（R07-HW-07-090）

R07-HW-07-090 面向 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。按 R07-HW-07-090 的记录，USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-090；对象：USB 转 SATA/NVMe 桥接（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-090）。

- R07-HW-07-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 SATA/NVMe 桥接（HW-07）：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 mount / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-07-090 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：掉电检测与超级电容/备份电源与BOOTCOUNT_ENV（R07-HW-07-090）

R07-HW-07-090 面向 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。就 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 而言，R07-HW-07-090，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-07-090 的故障与错误索引：

| 症状/错误线索（R07-HW-07-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-090 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-090）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：可复现步骤：USB 转 SATA/NVMe 桥接的掉电检测与超级电容/备份电源（R07-HW-07-090）

按 R07-HW-07-090 的记录，USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。R07-HW-07-090 针对 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，按 基础 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-HW-07-090）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-07-090 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-HW-07-090 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-090）。

- 主代码示例（R07-HW-07-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-090 | USB 转 SATA/NVMe 桥接 | 掉电检测与超级电容/备份电源 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；mount / ubiformat
DEV="mmcblk0"
echo "case=R07-HW-07-090 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-07-090.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-07-090.bin" || true
echo "expected 32 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-07-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-090 台架/跟踪检查：USB 转 SATA/NVMe 桥接 / 掉电检测与超级电容/备份电源
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-090 batch=HW-07 topic=sdcard pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-07-090：USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 出现 EIO，复现条件 32 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 BOOTCOUNT_ENV 状态与 mmcblk0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 4：USB 转 SATA/NVMe 桥接验收清单与归档（R07-HW-07-090）

对 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源，R07-HW-07-090，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。R07-HW-07-090 处理 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-07-090 交付前逐项勾选：
- [ ] 确认 USB 转 SATA/NVMe 桥接 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-07-090 已归档。
- [ ] 核对 R07-HW-07-090 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-090 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-07-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-090）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 转 SATA/NVMe 桥接 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：掉电检测与超级电容/备份电源背后的MMC_EXT_CSD与32 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-HW-07-090）

USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 在 R07-HW-07-090 里，从 MMC_EXT_CSD 与 BOOTCOUNT_ENV 的状态位入手，与下方平台参数速查表交叉核对。就 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 而言，R07-HW-07-090，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-07-090）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-07-090）：USB 转 SATA/NVMe 桥接 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-07-090）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-090 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-090 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-090） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 USB 转 SATA/NVMe 桥接 数据手册为准 |

- R07-HW-07-090 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-07-090） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：台架复核：USB 转 SATA/NVMe 桥接的掉电检测与超级电容/备份电源（R07-HW-07-090）

USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 在 R07-HW-07-090 里，在 5.0 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，不把计算值冒充实测波形。对 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 做稳定性测试，R07-HW-07-090 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-HW-07-090 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-090 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 7：USB 转 SATA/NVMe 桥接的基础版本差异与兼容（R07-HW-07-090）

R07-HW-07-090 处理 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。就 USB 转 SATA/NVMe 桥接 的 掉电检测与超级电容/备份电源 而言，R07-HW-07-090，评估 基础 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-07-090 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-090 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 mount 与 EIO。

- 兼容提醒（R07-HW-07-090）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-07-090）

> 以下链接把 R07-HW-07-090 中的 USB 转 SATA/NVMe 桥接 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw02-rust-storage/135-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-02）
- [Rust 路线项目 2 安全 OTA Bootloader：测量仪器与判据](/docs/course/r07-cr06-rust-storage-roadmap/014-ota-08-13-storage-measure-criteria)（课程路线 · CR-06）
- [RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch07-linux-soc-storage/008-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-07）
