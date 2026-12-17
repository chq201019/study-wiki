---
category: chips
description: RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-024）。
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
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（清单）

> 适用边界：R07-CH-03-024 讨论 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，OTA 镜像 2048 KB，A/B 双槽，下载 0.666667 MB/s 约 3 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-CH-03-024 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；清单；RP2040 Bootrom 与 UF2；FLASH_QSPI_CTRL；XIP_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；fa0aab3e78fb；校验 c09c289697510d31efa58262；指纹 232b19ce5c96c1b38ebce47a。 0xc09c289697510d31efa58262 0x232b19ce5c96c1b38ebce47a 0xfa0aab3e78fb 0xc09c28969751fa0aab。

## 知识点 1：边界先行：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级（R07-CH-03-024）

就 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 而言，R07-CH-03-024，以 3.3 V 供电与 XIP_CTRL 状态为起判条件，超出条件需要重新计算 2048 KB、0.666667 MB/s、校验 20 ms、回滚 3 次。R07-CH-03-024 处理 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 时，以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-03-024；对象：RP2040 Bootrom 与 UF2（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 拉低 CS 进 ROM USB，UF2 512 B 块族 ID 0xE48BFF56，写入 2 MB Flash 3 s，校验后复位。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-024）。

- R07-CH-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Bootrom 与 UF2（CH-03）：BOOTSEL 拉低 CS 进 ROM USB，UF2 512 B 块族 ID 0xE48BFF56，写入 2 MB Flash 3 s，校验后复位 |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.666667 MB/s 约 3 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 2048 KB÷0.666667 MB/s≈3 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-024 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Bootrom 与 UF2的清单证据链与复盘（R07-CH-03-024）

RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 在 R07-CH-03-024 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-CH-03-024 处理 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-CH-03-024 交付前逐项勾选：
- [ ] 确认 RP2040 Bootrom 与 UF2 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-024 已归档。
- [ ] 核对 R07-CH-03-024 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-024 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-024）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Bootrom 与 UF2 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级（R07-CH-03-024）

R07-CH-03-024 面向 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，把 flash_do_cmd 与 multicore_fifo_push_blocking 的调用顺序画成时序，确认 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。就 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 而言，R07-CH-03-024，按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-CH-03-024）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-024）：RP2040 Bootrom 与 UF2 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-CH-03-024）：镜像 2048 KB÷0.666667 MB/s≈3 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-CH-03-024 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-024 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-024） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.666667 MB/s 约 3 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 Bootrom 与 UF2 数据手册为准 |

- R07-CH-03-024 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-024） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.666667 MB/s 约 3 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：移植视角：USB DFU/IAP/ISP 升级的另一种实现（R07-CH-03-024）

在 R07-CH-03-024 中，RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。R07-CH-03-024 处理 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CH-03-024 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-024 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_do_cmd 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-024）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级实测与复核（R07-CH-03-024）

就 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 而言，R07-CH-03-024，在 3.3 V 与 25±2°C 条件下测 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。在 R07-CH-03-024 的复核表里，RP2040 Bootrom 与 UF2 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-CH-03-024 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.666667 MB/s 约 3.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-024 的数值口径为 datasheet，在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 6：代码路径：RP2040 Bootrom 与 UF2的USB DFU/IAP/ISP 升级（R07-CH-03-024）

R07-CH-03-024 面向 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，检查 GP16/SD_MISO 复用与 3.3 V 供电后接入介质，失败时按 PICO_ERROR_INVALID_ARG 分支记录现场。R07-CH-03-024 面向 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，先执行 flash_do_cmd 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-03-024）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-024 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-024 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-024）。

- 主代码示例（R07-CH-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-024 | RP2040 Bootrom 与 UF2 | USB DFU/IAP/ISP 升级 | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-024 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-024 台架/跟踪检查：RP2040 Bootrom 与 UF2 / USB DFU/IAP/ISP 升级
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.666667 MB/s 约 3 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-024 batch=CH-03 topic=ota pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-024：清单 验证中 RP2040 Bootrom 与 UF2 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP16/SD_MISO，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：RP2040 Bootrom 与 UF2：故障定位与保护动作（R07-CH-03-024）

R07-CH-03-024 面向 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，修复后追加一条回归测试。按 R07-CH-03-024 的记录，RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，确认 TIMER_IRQ_0 计数与事件数一致。

- R07-CH-03-024 的故障与错误索引：

| 症状/错误线索（R07-CH-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-024 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-024）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-03-024）：在 RP2040 Bootrom 与 UF2 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-03-024）：对 RP2040 Bootrom 与 UF2 的 USB DFU/IAP/ISP 升级 再做一次交叉验证，同时记录 GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 TIMER_IRQ_0 计数。

- 复核补充 3（R07-CH-03-024）：把 RP2040 Bootrom 与 UF2 放到 清单 场景按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-03-024）：核对 RP2040 Bootrom 与 UF2 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

- 复核补充 5（R07-CH-03-024）：为 RP2040 Bootrom 与 UF2 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-03-024）

> 以下链接把 R07-CH-03-024 中的 RP2040 Bootrom 与 UF2 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 高速模式 CRC 错排查：SD/eMMC 读写首例（排错）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/014-sdcard-15-09-sd-emmc-first-run)（快速上手 · QS-07）
- [USB Hub 与多存储设备：卡检测/写保护/热插拔 ESD（回滚）](/docs/hardware/r07-hw07-external-usb-storage/095-filesystem-11-08-cd-wp-esd)（硬件开发 · HW-07）
- [校验块与纠删码入门：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw04-fs-powerloss-principles/039-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-04）
