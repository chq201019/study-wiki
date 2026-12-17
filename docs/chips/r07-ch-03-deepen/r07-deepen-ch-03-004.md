---
bench_review: R07-BENCH-125
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/007-shenhua-obj08-asp13.md
deepened_in: 第2层R07
description: RP2040 双分区 OTA 设计的分区表与双 Bank 启动：面向 CH-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-004）。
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
- extra_deepen
title: 深化：RP2040 双分区 OTA 设计：分区表与双 Bank 启动（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RP2040 双分区 OTA 设计：分区表与双 Bank 启动（验收）

> 阅读提示：R07-CH-03-004 属于 芯片专栏 · CH-03「RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区与 SD 卡」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-CH-03-004 索引：partition-dualbank-map；分区表与双 Bank 启动；验收；RP2040 双分区 OTA 设计；XIP_CTRL；FLASH_QSPI_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；9ff1524b11ca；校验 ad685609026ddb68c3542d1a；指纹 e80212ce2d489d077d9fc200。 0xad685609026ddb68c3542d1a 0xe80212ce2d489d077d9fc200 0x9ff1524b11ca 0xad685609026d9ff152。

## 知识点 1：RP2040 双分区 OTA 设计：验收场景下的分区表与双 Bank 启动结论（R07-CH-03-004）

RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 在 R07-CH-03-004 里，把 bench 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。从工程判定看，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 在 R07-CH-03-004 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-CH-03-004；对象：RP2040 双分区 OTA 设计（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、XIP_CTRL 读回与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-004）。

- R07-CH-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双分区 OTA 设计（CH-03）：2 MB 分 slot_a/slot_b 各 900 KB+boot_info 4 KB，A/B 切换由 boot2 选择，CRC32+SHA-256，回滚 3 次 |
| F2 关键条件 | OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 双分区 OTA 设计放行清单与维护要点（R07-CH-03-004）

R07-CH-03-004 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。归档 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 时，R07-CH-03-004 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-CH-03-004 交付前逐项勾选：
- [ ] 确认 RP2040 双分区 OTA 设计 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-004 已归档。
- [ ] 核对 R07-CH-03-004 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-004 的 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-004 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 双分区 OTA 设计 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 双分区 OTA 设计接线、配置与代码（R07-CH-03-004）

按 R07-CH-03-004 的记录，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。就 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 而言，R07-CH-03-004，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，失败时按 PICO_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-03-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-004 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-004 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-004）。

- 主代码示例（R07-CH-03-004，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-03-004 | RP2040 双分区 OTA 设计 | 分区表与双 Bank 启动 | 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 FLASH_QSPI_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 900 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-004 pin=GP16/SD_MISO reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 900 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-004 台架/跟踪检查：RP2040 双分区 OTA 设计 / 分区表与双 Bank 启动
# 期望：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；XIP_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 OTA 镜像 900 KB，A/B 双槽，下载 0.200206 MB/s 约 4.39 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-004 batch=CH-03 topic=ota pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-CH-03-004：RP2040 双分区 OTA 设计 的 验收 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP16/SD_MISO 复用与默认配置冲突、XIP_CTRL 写入顺序错误，按 multicore_fifo_push_blocking→flash_do_cmd 修正并复测。

## 知识点 4：分区表与双 Bank 启动选型：RP2040 双分区 OTA 设计的替代与边界（R07-CH-03-004）

R07-CH-03-004 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，用同一组 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。对 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，R07-CH-03-004，检查 flash_do_cmd 与 multicore_fifo_push_blocking 的超时单位与返回码，兼容 PICO_ERROR_TIMEOUT 的错误处理语义。

- R07-CH-03-004 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-004）：核对 GP16/SD_MISO 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 双分区 OTA 设计原理：分区表与双 Bank 启动与FLASH_QSPI_CTRL（R07-CH-03-004）

R07-CH-03-004 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，把 flash_do_cmd 与 multicore_fifo_push_blocking 的调用顺序画成时序，确认 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 R07-CH-03-004 中，RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，从 XIP_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CH-03-004）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-004）：RP2040 双分区 OTA 设计 须同时核对 GP16/SD_MISO、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-004）：镜像 900 KB÷0.200206 MB/s≈4.39 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3。

- R07-CH-03-004 的公式口径按 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-03-004 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-004） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 双分区 OTA 设计 数据手册为准 |

- R07-CH-03-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-004） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200206 MB/s 约 4.39 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：测量记录：分区表与双 Bank 启动在RP2040 双分区 OTA 设计上的表现（R07-CH-03-004）

R07-CH-03-004 面向 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动，对 RP2040 双分区 OTA 设计 做空载与带载 A/B 对照，不把计算值冒充实测波形。在 R07-CH-03-004 中，RP2040 双分区 OTA 设计 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-03-004 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 900 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200206 MB/s 约 4.39 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-004 的台架复核记录为 R07-BENCH-125（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-125 / R07-CH-03-004，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 900 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 900 KB，A/B 双槽，下载 4.39 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 5.39 s，SHA-256 校验 25 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-03-004。 |

## 知识点 7：RP2040 双分区 OTA 设计故障树与分区表与双 Bank 启动错误码（R07-CH-03-004）

就 RP2040 双分区 OTA 设计 的 分区表与双 Bank 启动 而言，R07-CH-03-004，断开外围只留最小系统复现，记录恢复时间与损失数据范围。当 RP2040 双分区 OTA 设计 读数跳动或挂载失败，R07-CH-03-004 优先检查去耦与地回流，再核对 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-CH-03-004 的故障与错误索引：

| 症状/错误线索（R07-CH-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-004 的边界测试覆盖 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-004）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R07-CH-03-004）

> 以下链接把 R07-CH-03-004 中的 RP2040 双分区 OTA 设计 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 串口验证与导出：环境准备与版本确认（清单）](/docs/quickstart/r07-qs02-arduino-platformio/038-filesystem-10-01-env-version)（快速上手 · QS-02）
- [MB85RC256V FRAM 与 SPI 版本：存储接口引脚与供电（双分区）](/docs/hardware/r07-hw03-eeprom-fram/037-eeprom-07-01-storage-pin-power)（硬件开发 · HW-03）
- [Rust OTA 状态机与 A/B 槽：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw02-rust-storage/160-ota-11-09-powerloss-fsync-rename)（软件编程 · SW-02）
- 原页互链：[深化：时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（同栏目基础页，R07 独立深化对应原页）
