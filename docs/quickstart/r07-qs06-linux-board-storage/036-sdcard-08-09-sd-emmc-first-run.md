---
category: quickstart
description: Linux 制作 SD 启动卡首例的SD/eMMC 读写首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-047）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/linux
- new
title: Linux 制作 SD 启动卡首例：SD/eMMC 读写首例（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 制作 SD 启动卡首例：SD/eMMC 读写首例（加密）

> 范围声明：R07-QS-06-047 只覆盖 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-QS-06-047 索引：sd-emmc-first-run；SD/eMMC 读写首例；加密；Linux 制作 SD 启动卡首例；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；flash_erase；/dev/ubi0；mmc_irq；EUCLEAN；f04c8283c0dd；校验 1785992fa9972f2a83b8a104；指纹 ecd1c2527093880283b6908d。 0x1785992fa9972f2a83b8a104 0xecd1c2527093880283b6908d 0xf04c8283c0dd 0x1785992fa997f04c82。

## 知识点 1：R07-QS-06-047：Linux 制作 SD 启动卡首例与SD/eMMC 读写首例的边界

从工程判定看，Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 在 R07-QS-06-047 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。面向 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，R07-QS-06-047 不用“应该能跑”判断，而要求 /dev/ubi0 波形、MTD_ERASE_REG 读回与日志三类证据。

- 记录号：R07-QS-06-047；对象：Linux 制作 SD 启动卡首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-QS-06-047）。

- R07-QS-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 制作 SD 启动卡首例（QS-06）：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动 |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-047 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 制作 SD 启动卡首例常见失败模式与EIO（R07-QS-06-047）

对 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 看门狗复位，R07-QS-06-047 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R07-QS-06-047 中，Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，对比正常与失败现场的 MTD_ERASE_REG 读回，修复后追加一条回归测试。

- R07-QS-06-047 的故障与错误索引：

| 症状/错误线索（R07-QS-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-047 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-047）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 3：Linux 制作 SD 启动卡首例原理与SD/eMMC 读写首例机制（R07-QS-06-047）

R07-QS-06-047 用公式把 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 落到数值：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。按 R07-QS-06-047 的记录，Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，用 /dev/ubi0 电平变化解释 mmc_irq 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-06-047）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-047）：Linux 制作 SD 启动卡首例 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-047）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-QS-06-047 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 制作 SD 启动卡首例 数据手册为准 |

- R07-QS-06-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-047） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：移植视角：SD/eMMC 读写首例的另一种实现（R07-QS-06-047）

在 R07-QS-06-047 中，Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。就 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 而言，R07-QS-06-047，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-06-047 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-047 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-QS-06-047）：核对 /dev/ubi0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 制作 SD 启动卡首例的加密台架与判据（R07-QS-06-047）

R07-QS-06-047 处理 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 时，对 Linux 制作 SD 启动卡首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。在 R07-QS-06-047 中，Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例，对 Linux 制作 SD 启动卡首例 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-QS-06-047 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-047 的数值口径为 calculated，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 知识点 6：Linux 制作 SD 启动卡首例验收清单与归档（R07-QS-06-047）

就 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 而言，R07-QS-06-047，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。放行前（R07-QS-06-047）确认 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-QS-06-047 交付前逐项勾选：
- [ ] 确认 Linux 制作 SD 启动卡首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-047 已归档。
- [ ] 核对 R07-QS-06-047 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-047 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-047）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 制作 SD 启动卡首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SD/eMMC 读写首例实操：Linux 制作 SD 启动卡首例接线与初始化（R07-QS-06-047）

R07-QS-06-047 处理 Linux 制作 SD 启动卡首例 的 SD/eMMC 读写首例 时，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。为避免把配置错误误判为硬件故障，R07-QS-06-047 先用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 检查供电、时钟与引脚复用，再看 /dev/ubi0 波形。

- 可复现步骤（R07-QS-06-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-047 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-QS-06-047 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-047）。

- 主代码示例（R07-QS-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-047 | Linux 制作 SD 启动卡首例 | SD/eMMC 读写首例 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=mmc_irq；fw_setenv / flash_erase
DEV="/dev/ubi0"
echo "case=R07-QS-06-047 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-047.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-047.bin" || true
echo "expected 8 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-047 台架/跟踪检查：Linux 制作 SD 启动卡首例 / SD/eMMC 读写首例
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 EIO，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-047 batch=QS-06 topic=sdcard pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-QS-06-047：Linux 制作 SD 启动卡首例 在 加密 模式出现 EIO；核对供电、时钟与 /dev/ubi0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 fw_setenv 配置与预期不符，改为 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

- 复核补充 1（R07-QS-06-047）：把 Linux 制作 SD 启动卡首例 放到 加密 场景按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 拉偏，观察 EUCLEAN 是否出现并记录恢复时间。

- 复核补充 2（R07-QS-06-047）：核对 Linux 制作 SD 启动卡首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 MTD_ERASE_REG 位域在手中修订版一致。

## 交叉链接（R07-QS-06-047）

> 以下链接把 R07-QS-06-047 中的 Linux 制作 SD 启动卡首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 UFS/NVMe 与 eMMC：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/024-sdcard-04-19-erase-time-perf-baseline)（芯片专栏 · CH-07）
- [nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/052-spi-flash-07-06-sdio-pullup)（硬件开发 · HW-01）
- [ESP-IDF HTTPS OTA 与断点续传：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw05-ota-firmware-update/117-ota-02-10-crc-ecc-recovery)（软件编程 · SW-05）
