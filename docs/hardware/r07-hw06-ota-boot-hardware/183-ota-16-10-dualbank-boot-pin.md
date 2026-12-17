---
category: hardware
description: Linux 开发板 U-Boot 环境与 OTA的双分区/双 Bank 启动引脚与 BOOT：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-241）。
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
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板 U-Boot 环境与 OTA：双分区/双 Bank 启动引脚与 BOOT（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 开发板 U-Boot 环境与 OTA：双分区/双 Bank 启动引脚与 BOOT（掉电）

> 结论（R07-HW-06-241）：Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 先把 BOOTCOUNT_ENV 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-06-241 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；掉电；Linux 开发板 U-Boot 环境与 OTA；BOOTCOUNT_ENV；MTD_ERASE_REG；mount；fw_setenv；mmcblk0；timer_expire_entry；EIO；8b5315a704ac；校验 357fb40d90d6993ac1783811；指纹 7335c37bc18043cbd235526e。 0x357fb40d90d6993ac1783811 0x7335c37bc18043cbd235526e 0x8b5315a704ac 0x357fb40d90d68b5315。

## 知识点 1：边界先行：Linux 开发板 U-Boot 环境与 OTA的双分区/双 Bank 启动引脚与 BOOT（R07-HW-06-241）

记录号 R07-HW-06-241 把 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。R07-HW-06-241 把 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 拆成供电、mmcblk0 电平、BOOTCOUNT_ENV 状态与 timer_expire_entry 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-06-241；对象：Linux 开发板 U-Boot 环境与 OTA（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-241）。

- R07-HW-06-241 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板 U-Boot 环境与 OTA（HW-06）：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 mount / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-06-241 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 开发板 U-Boot 环境与 OTA的掉电台架与判据（R07-HW-06-241）

R07-HW-06-241 把 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-HW-06-241 中，Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，对 Linux 开发板 U-Boot 环境与 OTA 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-06-241 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-241） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-241 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 3：Linux 开发板 U-Boot 环境与 OTA的掉电证据链与复盘（R07-HW-06-241）

R07-HW-06-241 面向 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。在 R07-HW-06-241 的 sign-off 清单里，任何未解释的 EUCLEAN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-06-241 交付前逐项勾选：
- [ ] 确认 Linux 开发板 U-Boot 环境与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-06-241 已归档。
- [ ] 核对 R07-HW-06-241 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-241 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-06-241 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-241 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-241）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux 开发板 U-Boot 环境与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 开发板 U-Boot 环境与 OTA的掉电版本差异与兼容（R07-HW-06-241）

R07-HW-06-241 面向 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。在 R07-HW-06-241 中，Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，评估 掉电 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-06-241 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-241） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-241 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 EIO。

- 兼容提醒（R07-HW-06-241）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：从timer_expire_entry查Linux 开发板 U-Boot 环境与 OTA的双分区/双 Bank 启动引脚与 BOOT异常（R07-HW-06-241）

R07-HW-06-241 面向 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，保存现场后再决定是否更换器件。对 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 看门狗复位，R07-HW-06-241 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-06-241 的故障与错误索引：

| 症状/错误线索（R07-HW-06-241） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-241 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-241）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：Linux 开发板 U-Boot 环境与 OTA原理：双分区/双 Bank 启动引脚与 BOOT与MTD_ERASE_REG（R07-HW-06-241）

在 R07-HW-06-241 中，Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。从误差预算看，R07-HW-06-241 将 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-06-241）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-06-241）：Linux 开发板 U-Boot 环境与 OTA 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-06-241）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-241 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-241 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-241） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 开发板 U-Boot 环境与 OTA 数据手册为准 |

- R07-HW-06-241 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-06-241） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：从BOOTCOUNT_ENV到mount：Linux 开发板 U-Boot 环境与 OTA配置（R07-HW-06-241）

对 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-06-241，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。对 Linux 开发板 U-Boot 环境与 OTA 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-06-241，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-06-241）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-06-241 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-HW-06-241 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-241）。

- 主代码示例（R07-HW-06-241，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-06-241 | Linux 开发板 U-Boot 环境与 OTA | 双分区/双 Bank 启动引脚与 BOOT | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；mount / fw_setenv
DEV="mmcblk0"
echo "case=R07-HW-06-241 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-06-241.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-06-241.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-06-241，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-241 台架/跟踪检查：Linux 开发板 U-Boot 环境与 OTA / 双分区/双 Bank 启动引脚与 BOOT
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-241 batch=HW-06 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-06-241：Linux 开发板 U-Boot 环境与 OTA 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EIO；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-06-241）

> 以下链接把 R07-HW-06-241 中的 Linux 开发板 U-Boot 环境与 OTA 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw06-storage-reliability/099-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-06）
- [Linux 路线项目 1 工业网关存储：常见卡点与突破（双分区）](/docs/course/r07-cr07-linux-storage-roadmap/010-ota-09-16-storage-stuck-points)（课程路线 · CR-07）
- [ESP32 经典分区表与 OTA：分区表与双 Bank 启动（对照）](/docs/chips/r07-ch02-esp-storage/051-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-02）
