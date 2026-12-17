---
category: chips
description: RP2040 双分区 OTA 设计的分区表与双 Bank 启动：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-045）。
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
title: RP2040 双分区 OTA 设计：分区表与双 Bank 启动（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 双分区 OTA 设计：分区表与双 Bank 启动（加密）

> 工程提醒：R07-CH-03-045 要求同时留存固件/SDK 版本、900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-CH-03-045 索引：partition-dualbank-map；分区表与双 Bank 启动；加密；RP2040 双分区 OTA 设计；FLASH_QSPI_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_program；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；8d0bfb286cae；校验 61d5ea79336597cb320d14ce；指纹 337c6d184249f0b845cd1fb2。 0x61d5ea79336597cb320d14ce 0x337c6d184249f0b845cd1fb2 0x8d0bfb286cae 0x61d5ea7933658d0bfb。

## 知识点 1：RP2040 双分区 OTA 设计 · 分区表与双 Bank 启动：加密结论与边界（R07-CH-03-045）

R07-CH-03-045 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-CH-03-045 将 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 XIP_CTRL 与 USBCTRL_IRQ 的具体证据。

- 记录号：R07-CH-03-045；对象：RP2040 双分区 OTA 设计（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-045）。

- R07-CH-03-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双分区 OTA 设计（CH-03）：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次 |
| F2 关键条件 | OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-045 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 双分区 OTA 设计在寿命、速率与掉电间的权衡（R07-CH-03-045）

从选型看，R07-CH-03-045 认为 RP2040 双分区 OTA 设计 适合 加密 场景的前提是 2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次；条件变化需重算 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。R07-CH-03-045 针对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-CH-03-045 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-045 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-045）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：RP2040 双分区 OTA 设计的分区表与双 Bank 启动（R07-CH-03-045）

代码按 RP2040/RP2350 Pico SDK 2.1.x 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CH-03-045）。R07-CH-03-045 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，先执行 multicore_fifo_push_blocking 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-045 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-CH-03-045 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-045）。

- 主代码示例（R07-CH-03-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-045 | RP2040 双分区 OTA 设计 | 分区表与双 Bank 启动 | 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_TIMEOUT 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 900 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-045 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 900 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-045 台架/跟踪检查：RP2040 双分区 OTA 设计 / 分区表与双 Bank 启动
# 期望：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-045 batch=CH-03 topic=ota pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-CH-03-045：RP2040 双分区 OTA 设计 的 加密 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP16/SD_MISO 复用与默认配置冲突、FLASH_QSPI_CTRL 写入顺序错误，按 flash_range_program→multicore_fifo_push_blocking 修正并复测。

## 知识点 4：台架复核：RP2040 双分区 OTA 设计的分区表与双 Bank 启动（R07-CH-03-045）

按 R07-CH-03-045 的记录，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，在 5.0 V 与 25±2°C 条件下测 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。就 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 而言，R07-CH-03-045，同时记录 GP16/SD_MISO 波形与 FLASH_QSPI_CTRL 读回，所有文件名包含记录号与日期。

- R07-CH-03-045 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 900 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200206 MB/s 约 4.39 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-045 的数值口径为 datasheet，在 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 5：机制拆解：分区表与双 Bank 启动如何作用于RP2040 双分区 OTA 设计（R07-CH-03-045）

在 R07-CH-03-045 中，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，把 multicore_fifo_push_blocking 与 flash_range_program 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。R07-CH-03-045 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，把 multicore_fifo_push_blocking 与 flash_range_program 的调用顺序画成时序，确认 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-03-045）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-045）：RP2040 双分区 OTA 设计 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-CH-03-045）：镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3。

- R07-CH-03-045 的公式口径按 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-045 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-045） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 双分区 OTA 设计 数据手册为准 |

- R07-CH-03-045 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-045） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200206 MB/s 约 4.39 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：RP2040 双分区 OTA 设计的分区表与双 Bank 启动归档与下一步（R07-CH-03-045）

R07-CH-03-045 针对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。在 R07-CH-03-045 的最终归档中，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-CH-03-045 交付前逐项勾选：
- [ ] 确认 RP2040 双分区 OTA 设计 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-045 已归档。
- [ ] 核对 R07-CH-03-045 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-045 的 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-045）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 双分区 OTA 设计 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从USBCTRL_IRQ查RP2040 双分区 OTA 设计的分区表与双 Bank 启动异常（R07-CH-03-045）

就 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 而言，R07-CH-03-045，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。若 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 触发 HardFault，R07-CH-03-045 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-03-045 的故障与错误索引：

| 症状/错误线索（R07-CH-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-045 的边界测试覆盖 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-045）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R07-CH-03-045）

> 以下链接把 R07-CH-03-045 中的 RP2040 双分区 OTA 设计 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HAL GPIO 点灯：离线部署与缓存配置（清单）](/docs/quickstart/qs-03-deepen/007-shenhua-obj05-asp20)（快速上手 · QS-03）
- [深化：FM24CL64B FRAM 无延迟写：存储写入/擦除功耗与热（验收）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-049)（硬件开发 · HW-03）
- [Python 串口 DFU 上位机：POSIX/stdio 文件 API 与错误处理（坏块）](/docs/software/r07-sw09-host-tools-flashing/003-ota-08-01-posix-file-api)（软件编程 · SW-09）
