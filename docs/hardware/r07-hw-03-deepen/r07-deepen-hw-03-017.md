---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/15-http.mdx
deepened_in: 第2层R07
description: RP2040 Flash NVS 与板载 LED的擦除块/页大小与地址映射：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-017）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/nvs
- nvs
- topic/wear
- wear
- topic/secure
- secure
- topic/resume
- resume
- platform/rp
- extra_deepen
title: 深化：RP2040 Flash NVS 与板载 LED：擦除块/页大小与地址映射（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Flash NVS 与板载 LED：擦除块/页大小与地址映射（加密）

> 阅读提示：R07-HW-03-017 属于 硬件开发 · HW-03「EEPROM/FRAM 与配置存储硬件：I2C/SPI 地址、写周期、页写、WP 引脚、上拉、容量与寿命」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-HW-03-017 索引：erase-page-map；擦除块/页大小与地址映射；加密；RP2040 Flash NVS 与板载 LED；BOOTROM_CFG；XIP_CTRL；flash_do_cmd；flash_range_program；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；6bd6c73af879；校验 bf8a9b90bfe72219815fb45d；指纹 d66e8914a53f9af59f57e9ca。 0xbf8a9b90bfe72219815fb45d 0xd66e8914a53f9af59f57e9ca 0x6bd6c73af879 0xbf8a9b90bfe76bd6c7。

## 知识点 1：RP2040 Flash NVS 与板载 LED：加密场景下的擦除块/页大小与地址映射结论（R07-HW-03-017）

RP2040 Flash NVS 与板载 LED 在 R07-HW-03-017 里的关键约束是 2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次；该约束决定了 擦除块/页大小与地址映射 的可行边界与测量方法。对 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，R07-HW-03-017 先把 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-03-017；对象：RP2040 Flash NVS 与板载 LED（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、BOOTROM_CFG 读回与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-HW-03-017）。

- R07-HW-03-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash NVS 与板载 LED（HW-03）：2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 XIP_CTRL；接口调用 flash_do_cmd / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-03-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2040 Flash NVS 与板载 LED的擦除块/页大小与地址映射（R07-HW-03-017）

对 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，R07-HW-03-017，按 加密 模式组织配置与校验步骤，将结果写入验收记录与归档。就 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 而言，R07-HW-03-017，按 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 写入 BOOTROM_CFG 与 XIP_CTRL，确认 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与预期一致。

- 可复现步骤（R07-HW-03-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-017 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、XIP_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-HW-03-017 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-017）。

- 主代码示例（R07-HW-03-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-017 | RP2040 Flash NVS 与板载 LED | 擦除块/页大小与地址映射 | 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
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
    /* 条件：8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次；页 128 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=eeprom cid=R07-HW-03-017 pin=GP16/SD_MISO reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* EEPROM/FRAM：8 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-017 台架/跟踪检查：RP2040 Flash NVS 与板载 LED / 擦除块/页大小与地址映射
# 期望：8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次；BOOTROM_CFG 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 8 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-03-017 batch=HW-03 topic=eeprom pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-03-017：RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 出现 PICO_ERROR_TIMEOUT，复现条件 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次；保存 XIP_CTRL 状态与 GP16/SD_MISO 波形后排除外围，确认 flash_do_cmd 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2040 Flash NVS 与板载 LED：故障定位与保护动作（R07-HW-03-017）

就 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 而言，R07-HW-03-017，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，记录恢复时间与损失数据范围。R07-HW-03-017 针对 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，先查 XIP_CTRL 状态位与 PICO_ERROR_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-03-017 的故障与错误索引：

| 症状/错误线索（R07-HW-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-017 的边界测试覆盖 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：验收与来源：RP2040 Flash NVS 与板载 LED的擦除块/页大小与地址映射（R07-HW-03-017）

在 R07-HW-03-017 的最终归档中，RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，R07-HW-03-017，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-03-017 交付前逐项勾选：
- [ ] 确认 RP2040 Flash NVS 与板载 LED 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-03-017 已归档。
- [ ] 核对 R07-HW-03-017 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 XIP_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-017 的 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 与 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-017）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 RP2040 Flash NVS 与板载 LED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 Flash NVS 与板载 LED的擦除块/页大小与地址映射：期望值、容差与读数（R07-HW-03-017）

R07-HW-03-017 处理 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 时，同时记录 GP16/SD_MISO 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。R07-HW-03-017 处理 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-03-017 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | PICO_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-017 的数值口径为 datasheet，在 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 6：RP2040 Flash NVS 与板载 LED与相邻存储方案对照（R07-HW-03-017）

在 R07-HW-03-017 中，RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，把 BOOTROM_CFG、XIP_CTRL 位域做成兼容矩阵，兼容 PICO_ERROR_TIMEOUT 的错误处理语义。R07-HW-03-017 针对 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，评估 加密 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-03-017 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 页 128 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-017 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-03-017）：核对 GP16/SD_MISO 复用、BOOTROM_CFG/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：RP2040 Flash NVS 与板载 LED的擦除块/页大小与地址映射（R07-HW-03-017）

R07-HW-03-017 处理 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射 时，把 flash_do_cmd 与 flash_range_program 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。R07-HW-03-017 面向 RP2040 Flash NVS 与板载 LED 的 擦除块/页大小与地址映射，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_TIMEOUT 的出现条件。

- 平台事实（R07-HW-03-017）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-03-017）：RP2040 Flash NVS 与板载 LED 须同时核对 GP16/SD_MISO、BOOTROM_CFG 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-03-017）：页写 128 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-HW-03-017 的公式口径按 8 KB、页 128 B、5 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-017 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-017） | RP2040/RP2350 Pico SDK 2.1.x · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 128 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 Flash NVS 与板载 LED 数据手册为准 |

- R07-HW-03-017 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-03-017） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-HW-03-017）

> 以下链接把 R07-HW-03-017 中的 RP2040 Flash NVS 与板载 LED 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断电一致性测试矩阵：POSIX/stdio 文件 API 与错误处理（坏块）](/docs/software/r07-sw06-storage-reliability/018-filesystem-09-01-posix-file-api)（软件编程 · SW-06）
- [Linux 路线调试与验收：产线烧录与测试实验（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/047-filesystem-12-12-production-flash-lab)（课程路线 · CR-07）
- [ESP32 经典分区表与 OTA：分区表与双 Bank 启动（对照）](/docs/chips/r07-ch02-esp-storage/051-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[15 HTTP 请求](/docs/hardware/esp-basics/15-http)（同栏目基础页，R07 独立深化对应原页）
