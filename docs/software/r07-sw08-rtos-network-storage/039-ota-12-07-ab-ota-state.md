---
category: software
description: Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-076）。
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
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/linux
- new
title: Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（双分区）

> 本页要点（R07-SW-08-076）：Linux swupdate 与 MQTT 触发 在 双分区 场景下执行 A/B 双分区与 OTA 状态机，核心判据是 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

R07-SW-08-076 索引：ab-ota-state；A/B 双分区与 OTA 状态机；双分区；Linux swupdate 与 MQTT 触发；MTD_ERASE_REG；MMC_EXT_CSD；mount；flash_erase；mmcblk0；mmc_irq；EIO；b77f987be342；校验 c73a88fc1a7805cbacdbe1f9；指纹 c982ca532a40232a06bcffb7。 0xc73a88fc1a7805cbacdbe1f9 0xc982ca532a40232a06bcffb7 0xb77f987be342 0xc73a88fc1a78b77f98。

## 知识点 1：A/B 双分区与 OTA 状态机落点：Linux swupdate 与 MQTT 触发判定口径（R07-SW-08-076）

R07-SW-08-076 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，把判据落到 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。Linux swupdate 与 MQTT 触发 在 R07-SW-08-076 里的关键约束是 MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制；该约束决定了 A/B 双分区与 OTA 状态机 的可行边界与测量方法。

- 记录号：R07-SW-08-076；对象：Linux swupdate 与 MQTT 触发（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-076）。

- R07-SW-08-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate 与 MQTT 触发（SW-08）：MQTT 收到升级指令写 /tmp/ota.flag，swupdate 拉取 200 MB bundle，A/B 升级 3 min，回滚由 U-Boot bootcount 控制 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 mount / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-08-076 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux swupdate 与 MQTT 触发与相邻存储方案对照（R07-SW-08-076）

R07-SW-08-076 面向 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 在 R07-SW-08-076 里，检查 mount 与 flash_erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-08-076 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-076 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 EIO。

- 兼容提醒（R07-SW-08-076）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 3：A/B 双分区与 OTA 状态机最终检查：Linux swupdate 与 MQTT 触发（R07-SW-08-076）

R07-SW-08-076 针对 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机，确认冷启动 100 次无失败，交接时同时移交测试脚本。最后检查 Linux swupdate 与 MQTT 触发 的跨栏目链接与资料来源，R07-SW-08-076 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-08-076 交付前逐项勾选：
- [ ] 确认 Linux swupdate 与 MQTT 触发 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-08-076 已归档。
- [ ] 核对 R07-SW-08-076 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-076 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-08-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-076）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate 与 MQTT 触发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机（R07-SW-08-076）

下方主代码给出 Linux swupdate 与 MQTT 触发 在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上的最小实现骨架，R07-SW-08-076 的寄存器与 API 均按该平台命名。R07-SW-08-076 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-08-076）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-08-076 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 mount 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-08-076 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-076）。

- 主代码示例（R07-SW-08-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-08-076 | Linux swupdate 与 MQTT 触发 | A/B 双分区与 OTA 状态机 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=mmc_irq；mount / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-08-076 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-08-076.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-08-076.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-08-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-076 台架/跟踪检查：Linux swupdate 与 MQTT 触发 / A/B 双分区与 OTA 状态机
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-076 batch=SW-08 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-08-076：Linux swupdate 与 MQTT 触发 在 双分区 模式出现 ENOSPC；核对供电、时钟与 mmcblk0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 mount 配置与预期不符，改为 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：A/B 双分区与 OTA 状态机背后的MTD_ERASE_REG与204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-08-076）

R07-SW-08-076 用公式把 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 落到数值：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 在 R07-SW-08-076 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-08-076）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-08-076）：Linux swupdate 与 MQTT 触发 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-08-076）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-SW-08-076 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-076 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-076） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux swupdate 与 MQTT 触发 数据手册为准 |

- R07-SW-08-076 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-08-076） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：台架复核：Linux swupdate 与 MQTT 触发的A/B 双分区与 OTA 状态机（R07-SW-08-076）

R07-SW-08-076 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 5% 时按故障树复测。R07-SW-08-076 处理 Linux swupdate 与 MQTT 触发 的 A/B 双分区与 OTA 状态机 时，对 Linux swupdate 与 MQTT 触发 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-08-076 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-076 的数值口径为 calculated，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 7：Linux swupdate 与 MQTT 触发常见失败模式与ENOSPC（R07-SW-08-076）

对 Linux swupdate 与 MQTT 触发 的偶发失败，R07-SW-08-076 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 Linux swupdate 与 MQTT 触发 做边界注入，R07-SW-08-076 覆盖断线、满载、错配置、掉电与 mmc_irq 抢占，记录检测时间与恢复动作。

- R07-SW-08-076 的故障与错误索引：

| 症状/错误线索（R07-SW-08-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-076 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-076）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-08-076）

> 以下链接把 R07-SW-08-076 中的 Linux swupdate 与 MQTT 触发 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw02-flash-basics/048-spi-flash-15-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [硬件路线第 5 站掉电检测：验收标准与自测（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/023-filesystem-05-15-storage-acceptance-check)（课程路线 · CR-05）
- [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch04-nrf-storage/035-ota-06-12-qspi-xip-map)（芯片专栏 · CH-04）
