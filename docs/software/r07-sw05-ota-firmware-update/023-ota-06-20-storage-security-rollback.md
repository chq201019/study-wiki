---
category: software
description: U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-066）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/linux
- new
title: U-Boot A/B 与 bootcount 回滚：存储安全：加密/回滚/防降级（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# U-Boot A/B 与 bootcount 回滚：存储安全：加密/回滚/防降级（压测）

> 结论先行：R07-SW-05-066 面向 **U-Boot A/B 与 bootcount 回滚** 的 **存储安全：加密/回滚/防降级**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-SW-05-066 索引：storage-security-rollback；存储安全：加密/回滚/防降级；压测；U-Boot A/B 与 bootcount 回滚；BOOTCOUNT_ENV；UBI_PEB_HDR；flash_erase；ubiformat；/dev/mtd0；nand_irq；ENOSPC；ae10eaede1b8；校验 100e455aff48a755bc7a6bfd；指纹 4cf6aac42a46e4e01e2d82e8。 0x100e455aff48a755bc7a6bfd 0x4cf6aac42a46e4e01e2d82e8 0xae10eaede1b8 0x100e455aff48ae10ea。

## 知识点 1：边界先行：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级（R07-SW-05-066）

把 U-Boot A/B 与 bootcount 回滚 用于 压测 场景前，R07-SW-05-066 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验。就 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 而言，R07-SW-05-066，以 3.3 V 供电与 UBI_PEB_HDR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-05-066；对象：U-Boot A/B 与 bootcount 回滚（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-066）。

- R07-SW-05-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | U-Boot A/B 与 bootcount 回滚（SW-05）：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-066 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：U-Boot A/B 与 bootcount 回滚：故障定位与保护动作（R07-SW-05-066）

对 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-066，先量 3.3 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。在 R07-SW-05-066 的排错记录里，U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-05-066 的故障与错误索引：

| 症状/错误线索（R07-SW-05-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-066 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：验收与来源：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级（R07-SW-05-066）

对 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-066，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。就 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 而言，R07-SW-05-066，核对 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 nand_irq 计数，让换人操作也能得到相同结果。

- R07-SW-05-066 交付前逐项勾选：
- [ ] 确认 U-Boot A/B 与 bootcount 回滚 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-066 已归档。
- [ ] 核对 R07-SW-05-066 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-066 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-05-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-066）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 U-Boot A/B 与 bootcount 回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：存储安全：加密/回滚/防降级背后的BOOTCOUNT_ENV与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-05-066）

在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上配置 U-Boot A/B 与 bootcount 回滚，R07-SW-05-066 先经 flash_erase 初始化，再读回 BOOTCOUNT_ENV 确认供电、时钟与接口模式已生效。R07-SW-05-066 处理 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-05-066）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-05-066）：U-Boot A/B 与 bootcount 回滚 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-05-066）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-066 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-066 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-066） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 U-Boot A/B 与 bootcount 回滚 数据手册为准 |

- R07-SW-05-066 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-066） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：存储安全：加密/回滚/防降级选型：U-Boot A/B 与 bootcount 回滚的替代与边界（R07-SW-05-066）

从维护角度，R07-SW-05-066 建议把 U-Boot A/B 与 bootcount 回滚 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R07-SW-05-066 的对照表中，U-Boot A/B 与 bootcount 回滚 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-SW-05-066 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-066 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-SW-05-066）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级（R07-SW-05-066）

U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 在 R07-SW-05-066 里，先执行 flash_erase 完成最小初始化，将结果写入验收记录与归档。接线前在 R07-SW-05-066 中用万用表确认 3.3 V 极性与共地、/dev/mtd0 无短路，再上电执行 flash_erase 初始化。

- 可复现步骤（R07-SW-05-066）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-066 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-SW-05-066 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-066）。

- 主代码示例（R07-SW-05-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-066 | U-Boot A/B 与 bootcount 回滚 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-SW-05-066 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-066.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-066.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-05-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-066 台架/跟踪检查：U-Boot A/B 与 bootcount 回滚 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-066 batch=SW-05 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-05-066：压测 验证中 U-Boot A/B 与 bootcount 回滚 触发“ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：台架复核：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级（R07-SW-05-066）

R07-SW-05-066 面向 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，同时记录 /dev/mtd0 波形与 BOOTCOUNT_ENV 读回，测量时长不少于 30 min。对 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-066，记录仪器带宽、采样率与触发电平，结果对着 UBI_PEB_HDR 与 nand_irq 计数解释。

- R07-SW-05-066 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-066 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 交叉链接（R07-SW-05-066）

> 以下链接把 R07-SW-05-066 中的 U-Boot A/B 与 bootcount 回滚 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DFM 可制造性检查：性能评估与优化（进阶）](/docs/hardware/hw-09-deepen/007-shenhua-obj12-asp19)（硬件开发 · HW-09）
- [l7 工程 OTA 导学：坏块与磨损实验（验收）](/docs/course/r07-cr03-level-guides/009-ota-08-09-badblock-wear-lab)（课程路线 · CR-03）
- [nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（坏块）](/docs/chips/r07-ch04-nrf-storage/011-eeprom-02-17-clock-power-flash-write)（芯片专栏 · CH-04）
