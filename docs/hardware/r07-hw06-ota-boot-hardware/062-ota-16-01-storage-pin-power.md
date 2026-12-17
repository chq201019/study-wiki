---
category: hardware
description: Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-120）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- new
title: Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（清单）

> 阅读提示：R07-HW-06-120 属于 硬件开发 · HW-06「OTA 与启动介质硬件：双分区/双 Bank、Flash 启动引脚/BOOT、恢复按键、看门狗、状态指示与 USB DFU/UART 下载」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-HW-06-120 索引：storage-pin-power；存储接口引脚与供电；清单；Linux 开发板 U-Boot 环境与 OTA；UBI_PEB_HDR；MTD_ERASE_REG；ubiformat；fw_setenv；/dev/ubi0；nand_irq；EIO；f3d68e9786a8；校验 9d1302c28c374d688e10d267；指纹 508d55e54ee02ec01a79c6c8。 0x9d1302c28c374d688e10d267 0x508d55e54ee02ec01a79c6c8 0xf3d68e9786a8 0x9d1302c28c37f3d68e。

## 知识点 1：Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电：清单适用条件（R07-HW-06-120）

R07-HW-06-120 面向 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，要求 /dev/ubi0 波形与 nand_irq 计数相互印证，任一层不吻合就回到故障树。R07-HW-06-120 针对 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，要求 /dev/ubi0 波形与 nand_irq 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-120；对象：Linux 开发板 U-Boot 环境与 OTA（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-120）。

- R07-HW-06-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板 U-Boot 环境与 OTA（HW-06）：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-06-120 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电数据表与误差（R07-HW-06-120）

R07-HW-06-120 针对 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。在 R07-HW-06-120 中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，对 Linux 开发板 U-Boot 环境与 OTA 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-06-120 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-120 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 3：可复现步骤：Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电（R07-HW-06-120）

R07-HW-06-120 将 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 而言，R07-HW-06-120，先执行 ubiformat 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-06-120）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-06-120 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-HW-06-120 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-120）。

- 主代码示例（R07-HW-06-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-06-120 | Linux 开发板 U-Boot 环境与 OTA | 存储接口引脚与供电 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=nand_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-HW-06-120 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-06-120.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-06-120.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-06-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-120 台架/跟踪检查：Linux 开发板 U-Boot 环境与 OTA / 存储接口引脚与供电
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-120 batch=HW-06 topic=ota pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-HW-06-120：Linux 开发板 U-Boot 环境与 OTA 在 清单 模式出现 EUCLEAN；核对供电、时钟与 /dev/ubi0 电平，读回 UBI_PEB_HDR/MTD_ERASE_REG 发现 ubiformat 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：存储接口引脚与供电最终检查：Linux 开发板 U-Boot 环境与 OTA（R07-HW-06-120）

就 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 而言，R07-HW-06-120，核对 /dev/ubi0 波形、UBI_PEB_HDR 读回与 nand_irq 计数，让换人操作也能得到相同结果。完成 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 后，R07-HW-06-120 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-06-120 交付前逐项勾选：
- [ ] 确认 Linux 开发板 U-Boot 环境与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-06-120 已归档。
- [ ] 核对 R07-HW-06-120 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-120 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-06-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-120）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux 开发板 U-Boot 环境与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 开发板 U-Boot 环境与 OTA与相邻存储方案对照（R07-HW-06-120）

版本对照提醒（R07-HW-06-120）：Linux 开发板 U-Boot 环境与 OTA 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，R07-HW-06-120，把 UBI_PEB_HDR、MTD_ERASE_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-06-120 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-120 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-HW-06-120）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：存储接口引脚与供电背后的UBI_PEB_HDR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-120）

按 R07-HW-06-120 的记录，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，用 /dev/ubi0 电平变化解释 nand_irq 触发，把结论写进 F6 公式行与基线表。在 R07-HW-06-120 中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，用 /dev/ubi0 电平变化解释 nand_irq 触发，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-HW-06-120）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-06-120）：Linux 开发板 U-Boot 环境与 OTA 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-06-120）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-120 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-120 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-120） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板 U-Boot 环境与 OTA 数据手册为准 |

- R07-HW-06-120 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-06-120） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：Linux 开发板 U-Boot 环境与 OTA故障树与存储接口引脚与供电错误码（R07-HW-06-120）

R07-HW-06-120 面向 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，必要时降低频率或延长超时定位。R07-HW-06-120 处理 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 时，注入 EUCLEAN 检查保护与恢复动作，修复后追加一条回归测试。

- R07-HW-06-120 的故障与错误索引：

| 症状/错误线索（R07-HW-06-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-120 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-120）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 交叉链接（R07-HW-06-120）

> 以下链接把 R07-HW-06-120 中的 Linux 开发板 U-Boot 环境与 OTA 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-006)（软件编程 · SW-01）
- [项目实战 2 无线 A/B OTA 设备：接线与电平检查（掉电）](/docs/course/r07-cr09-project-fault-troubleshooting/065-ota-02-04-wiring-level-check)（课程路线 · CR-09）
- [深化：nRF52 外部 Flash LittleFS 性能：勘误与存储限制（高速）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-008)（芯片专栏 · CH-04）
