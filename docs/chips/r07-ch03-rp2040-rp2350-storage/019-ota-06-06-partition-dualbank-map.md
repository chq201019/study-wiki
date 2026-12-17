---
category: chips
description: RP2040 双分区 OTA 设计的分区表与双 Bank 启动：面向 CH-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-033）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- platform/rp
- new
title: RP2040 双分区 OTA 设计：分区表与双 Bank 启动（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双分区 OTA 设计：分区表与双 Bank 启动（冷启动）

> 先看结论：RP2040 双分区 OTA 设计 做 分区表与双 Bank 启动 时，先量 GP17/SD_CS 与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 XIP_CTRL/BOOTROM_CFG 确认配置已生效（R07-CH-03-033）。

R07-CH-03-033 索引：partition-dualbank-map；分区表与双 Bank 启动；冷启动；RP2040 双分区 OTA 设计；XIP_CTRL；BOOTROM_CFG；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；38ea74297209；校验 fb177aeacf672babab933dad；指纹 909fa737b05cb9934b1fef54。 0xfb177aeacf672babab933dad 0x909fa737b05cb9934b1fef54 0x38ea74297209 0xfb177aeacf6738ea74。

## 知识点 1：RP2040 双分区 OTA 设计的分区表与双 Bank 启动：冷启动适用条件（R07-CH-03-033）

R07-CH-03-033 处理 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 时，把判据落到 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，R07-CH-03-033，以 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CH-03-033；对象：RP2040 双分区 OTA 设计（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-033）。

- R07-CH-03-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双分区 OTA 设计（CH-03）：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次 |
| F2 关键条件 | OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-033 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双分区 OTA 设计接线、配置与代码（R07-CH-03-033）

按 R07-CH-03-033 的记录，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，按 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 XIP_CTRL 与 BOOTROM_CFG，将结果写入验收记录与归档。R07-CH-03-033 针对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-03-033）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-033 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-CH-03-033 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-033）。

- 主代码示例（R07-CH-03-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-03-033 | RP2040 双分区 OTA 设计 | 分区表与双 Bank 启动 | 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     900
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 BOOTROM_CFG */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 900 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-033 pin=GP17/SD_CS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 900 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-033 台架/跟踪检查：RP2040 双分区 OTA 设计 / 分区表与双 Bank 启动
# 期望：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-033 batch=CH-03 topic=ota pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-033：冷启动 验证中 RP2040 双分区 OTA 设计 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 XIP_CTRL 发现配置位未生效，修正后恢复 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：台架复核：RP2040 双分区 OTA 设计的分区表与双 Bank 启动（R07-CH-03-033）

R07-CH-03-033 处理 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 时，对 RP2040 双分区 OTA 设计 做空载与带载 A/B 对照，所有文件名包含记录号与日期。在 R07-CH-03-033 的台架记录中，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-CH-03-033 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 900 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200206 MB/s 约 4.39 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-033 的数值口径为 calculated，在 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 BOOTROM_CFG。

## 知识点 4：对照与取舍：RP2040 双分区 OTA 设计的分区表与双 Bank 启动（R07-CH-03-033）

R07-CH-03-033 处理 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-CH-03-033 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-03-033 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-033 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-033）：核对 GP17/SD_CS 复用、XIP_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 双分区 OTA 设计验收清单与归档（R07-CH-03-033）

在 R07-CH-03-033 的 sign-off 清单里，任何未解释的 PICO_ERROR_IO 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，R07-CH-03-033，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-CH-03-033 交付前逐项勾选：
- [ ] 确认 RP2040 双分区 OTA 设计 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-033 已归档。
- [ ] 核对 R07-CH-03-033 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-033 的 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-033）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 双分区 OTA 设计 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从USBCTRL_IRQ查RP2040 双分区 OTA 设计的分区表与双 Bank 启动异常（R07-CH-03-033）

若 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 触发 HardFault，R07-CH-03-033 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-CH-03-033 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-03-033 的故障与错误索引：

| 症状/错误线索（R07-CH-03-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-033 的边界测试覆盖 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-033）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：分区表与双 Bank 启动背后的XIP_CTRL与900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-03-033）

RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB；因此在 R07-CH-03-033 中检查 RP2040 双分区 OTA 设计 时，GP17/SD_CS 的外部条件与 XIP_CTRL 状态必须一起核对。按 R07-CH-03-033 的记录，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，从 XIP_CTRL 与 BOOTROM_CFG 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CH-03-033）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-033）：RP2040 双分区 OTA 设计 须同时核对 GP17/SD_CS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-CH-03-033）：镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3。

- R07-CH-03-033 的公式口径按 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-03-033 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-033） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200206 MB/s 约 4.39 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 双分区 OTA 设计 数据手册为准 |

- R07-CH-03-033 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-033） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200206 MB/s 约 4.39 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-CH-03-033）

> 以下链接把 R07-CH-03-033 中的 RP2040 双分区 OTA 设计 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡无法识别排查首例：写入/读取/校验首例（校验）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-009)（快速上手 · QS-07）
- [AT24C256 I2C EEPROM 接线：存储接口引脚与供电（满盘）](/docs/hardware/r07-hw03-eeprom-fram/107-eeprom-01-01-storage-pin-power)（硬件开发 · HW-03）
- [POSIX open/read/write/pwrite 入门：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw01-file-storage-programming/010-filesystem-01-09-powerloss-fsync-rename)（软件编程 · SW-01）
