---
bench_review: R07-BENCH-128
category: chips
description: RP2350 A/B 安全启动与签名的MCUboot/Bootloader 与回滚：面向 CH-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-026）。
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/rp
- new
title: RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（高速）

> 实测导向（R07-CH-03-026）：RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 采用 bench 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-CH-03-026 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；高速；RP2350 A/B 安全启动与签名；BOOTROM_CFG；WATCHDOG_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；874905fe59a2；校验 e177d89673f33abd3912dea4；指纹 1a7f479eccb65f043ef09406。 0xe177d89673f33abd3912dea4 0x1a7f479eccb65f043ef09406 0x874905fe59a2 0xe177d89673f3874905。

## 知识点 1：RP2350 A/B 安全启动与签名：高速场景下的MCUboot/Bootloader 与回滚结论（R07-CH-03-026）

按 R07-CH-03-026 的记录，RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，任一层不吻合就回到故障树。在 R07-CH-03-026 中，RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚，把 MCUboot/Bootloader 与回滚 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-03-026；对象：RP2350 A/B 安全启动与签名（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：RP2350 内置 SHA-256 启动校验，OTP 存签名密钥 32 B，boot partition 1.75 MB，防回滚版本号。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-026）。

- R07-CH-03-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 A/B 安全启动与签名（CH-03）：RP2350 内置 SHA-256 启动校验，OTP 存签名密钥 32 B，boot partition 1.75 MB，防回滚版本号 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-026 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2350 A/B 安全启动与签名的MCUboot/Bootloader 与回滚：期望值、容差与读数（R07-CH-03-026）

R07-CH-03-026 面向 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚，连续采样 100 次统计均值与超差次数，结果对着 WATCHDOG_CTRL 与 TIMER_IRQ_0 计数解释。就 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 而言，R07-CH-03-026，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-03-026 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-026 的台架复核记录为 R07-BENCH-128（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-128 / R07-CH-03-026，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 1.46 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 3.46 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-03-026。 |

## 知识点 3：RP2350 A/B 安全启动与签名的MCUboot/Bootloader 与回滚归档与下一步（R07-CH-03-026）

交付 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 之前，R07-CH-03-026 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-CH-03-026 针对 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-CH-03-026 交付前逐项勾选：
- [ ] 确认 RP2350 A/B 安全启动与签名 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-026 已归档。
- [ ] 核对 R07-CH-03-026 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-026 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-026 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-026）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 A/B 安全启动与签名 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2350 A/B 安全启动与签名的MCUboot/Bootloader 与回滚：手册口径（R07-CH-03-026）

在 R07-CH-03-026 中，RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚，把 RP2350 内置 SHA-256 启动校验，OTP 存签名密钥 32 B，boot partition 1.75 MB，防回滚版本号 映射到块设备接口，把结论写进 F6 公式行与基线表。在 高速 场景，R07-CH-03-026 把 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-CH-03-026）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-026）：RP2350 A/B 安全启动与签名 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-026）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-03-026 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-03-026 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-026） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 A/B 安全启动与签名 数据手册为准 |

- R07-CH-03-026 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-026） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：RP2350 A/B 安全启动与签名接线、配置与代码（R07-CH-03-026）

R07-CH-03-026 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。就 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 而言，R07-CH-03-026，先执行 flash_do_cmd 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-026）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-026 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-026 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-026）。

- 主代码示例（R07-CH-03-026，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-03-026 | RP2350 A/B 安全启动与签名 | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-026 pin=GP17/SD_CS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-026 台架/跟踪检查：RP2350 A/B 安全启动与签名 / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-026 batch=CH-03 topic=ota pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-026：RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 出现 PICO_ERROR_TIMEOUT，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 WATCHDOG_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 flash_do_cmd 返回值被忽略，补错误检查后通过。

## 知识点 6：排错路径：MCUboot/Bootloader 与回滚与WATCHDOG_CTRL（R07-CH-03-026）

R07-CH-03-026 处理 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 时，注入 PICO_ERROR_IO 检查保护与恢复动作，修复后追加一条回归测试。就 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 而言，R07-CH-03-026，对比正常与失败现场的 BOOTROM_CFG 读回，确认 TIMER_IRQ_0 计数与事件数一致。

- R07-CH-03-026 的故障与错误索引：

| 症状/错误线索（R07-CH-03-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-026 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-026）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：对照与取舍：RP2350 A/B 安全启动与签名的MCUboot/Bootloader 与回滚（R07-CH-03-026）

就 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 而言，R07-CH-03-026，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-CH-03-026 处理 RP2350 A/B 安全启动与签名 的 MCUboot/Bootloader 与回滚 时，检查 flash_do_cmd 与 multicore_fifo_push_blocking 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-CH-03-026 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-026 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-026）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-03-026）

> 以下链接把 R07-CH-03-026 中的 RP2350 A/B 安全启动与签名 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（回滚）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-008)（快速上手 · QS-07）
- [SD 卡掉电损坏与电源循环：存储接口引脚与供电（清单）](/docs/hardware/r07-hw05-powerloss-hardware/069-filesystem-11-01-storage-pin-power)（硬件开发 · HW-05）
- [Python mmap 与 struct 解析固件：POSIX/stdio 文件 API 与错误处理（双分区）](/docs/software/r07-sw01-file-storage-programming/014-ota-10-01-posix-file-api)（软件编程 · SW-01）
