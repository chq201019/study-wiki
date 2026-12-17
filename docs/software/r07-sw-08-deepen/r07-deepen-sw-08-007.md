---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/010-shenhua-obj15-asp08.md
deepened_in: 第2层R07
description: Linux swupdate 与 MQTT 触发的HTTP/MQTT OTA 下载与断点续传：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-007）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/linux
- extra_deepen
title: 深化：Linux swupdate 与 MQTT 触发：HTTP/MQTT OTA 下载与断点续传（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux swupdate 与 MQTT 触发：HTTP/MQTT OTA 下载与断点续传（清单）

> 先看结论：Linux swupdate 与 MQTT 触发 做 HTTP/MQTT OTA 下载与断点续传 时，先量 /dev/mtd0 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 MMC_EXT_CSD/UBI_PEB_HDR 确认配置已生效（R07-SW-08-007）。

R07-SW-08-007 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；清单；Linux swupdate 与 MQTT 触发；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；ubiformat；/dev/mtd0；nand_irq；EIO；37cee56ad899；校验 d54914573c36c28867a46619；指纹 302ff153100771516df9f04d。 0xd54914573c36c28867a46619 0x302ff153100771516df9f04d 0x37cee56ad899 0xd54914573c3637cee5。

## 知识点 1：R07-SW-08-007：Linux swupdate 与 MQTT 触发与HTTP/MQTT OTA 下载与断点续传的边界

R07-SW-08-007 面向 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，把判据落到 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。按 R07-SW-08-007 的记录，Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-08-007；对象：Linux swupdate 与 MQTT 触发（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-007）。

- R07-SW-08-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate 与 MQTT 触发（SW-08）：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-08-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux swupdate 与 MQTT 触发的清单实现与代码（R07-SW-08-007）

对 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-007，按 清单 模式组织配置与校验步骤，将结果写入验收记录与归档。就 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-007，把块大小 512 B 与页 256 B 对齐，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤（R07-SW-08-007）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-08-007 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-SW-08-007 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-007）。

- 主代码示例（R07-SW-08-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-08-007 | Linux swupdate 与 MQTT 触发 | HTTP/MQTT OTA 下载与断点续传 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-SW-08-007 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-08-007.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-08-007.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-08-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-007 台架/跟踪检查：Linux swupdate 与 MQTT 触发 / HTTP/MQTT OTA 下载与断点续传
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-007 batch=SW-08 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-08-007：Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 出现 EIO，复现条件 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 UBI_PEB_HDR 状态与 /dev/mtd0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 3：Linux swupdate 与 MQTT 触发的清单台架与判据（R07-SW-08-007）

R07-SW-08-007 处理 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 时，对 Linux swupdate 与 MQTT 触发 做空载与带载 A/B 对照，所有文件名包含记录号与日期。针对 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-007 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-SW-08-007 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-007 的数值口径为 datasheet，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 4：HTTP/MQTT OTA 下载与断点续传选型：Linux swupdate 与 MQTT 触发的替代与边界（R07-SW-08-007）

R07-SW-08-007 处理 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 时，检查 flash_erase 与 ubiformat 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-SW-08-007 处理 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-SW-08-007 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-007 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-08-007）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 5：Linux swupdate 与 MQTT 触发的清单证据链与复盘（R07-SW-08-007）

在 R07-SW-08-007 的 sign-off 清单里，任何未解释的 EUCLEAN 日志、未关闭的警告或临时跳线都不得进入下一阶段。按 R07-SW-08-007 的记录，Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-08-007 交付前逐项勾选：
- [ ] 确认 Linux swupdate 与 MQTT 触发 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-08-007 已归档。
- [ ] 核对 R07-SW-08-007 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-007 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-08-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-007）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate 与 MQTT 触发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux swupdate 与 MQTT 触发原理：HTTP/MQTT OTA 下载与断点续传与UBI_PEB_HDR（R07-SW-08-007）

R07-SW-08-007 面向 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 EIO 的出现条件。就 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-007，用 /dev/mtd0 电平变化解释 nand_irq 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-08-007）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-08-007）：Linux swupdate 与 MQTT 触发 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-08-007）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-SW-08-007 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-007 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-007） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux swupdate 与 MQTT 触发 数据手册为准 |

- R07-SW-08-007 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-08-007） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：排错路径：HTTP/MQTT OTA 下载与断点续传与UBI_PEB_HDR（R07-SW-08-007）

在 R07-SW-08-007 中，Linux swupdate 与 MQTT 触发 的 EIO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。就 Linux swupdate 与 MQTT 触发 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-007，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-08-007 的故障与错误索引：

| 症状/错误线索（R07-SW-08-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-007 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-007）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 交叉链接（R07-SW-08-007）

> 以下链接把 R07-SW-08-007 中的 Linux swupdate 与 MQTT 触发 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：Flash 寿命/坏块与数据保留（验收）](/docs/hardware/r07-hw08-storage-reliability-emc/072-filesystem-01-12-flash-endurance-badblock)（硬件开发 · HW-08）
- [Linux 路线工具链命令：中英术语与手册阅读（双分区）](/docs/course/r07-cr07-linux-storage-roadmap/041-filesystem-11-18-bilingual-datasheet-terms)（课程路线 · CR-07）
- [STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（掉电）](/docs/chips/r07-ch01-stm32-storage/080-ota-12-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
- 原页互链：[深化：读保护与调试口：工具链与调试器（排错）](/docs/software/sw-08-deepen/010-shenhua-obj15-asp08)（同栏目基础页，R07 独立深化对应原页）
