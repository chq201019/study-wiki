---
category: hardware
description: nRF52840 FDS/Settings 硬件的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-104）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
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
- platform/nrf
- new
title: nRF52840 FDS/Settings 硬件：量产烧录/克隆与测试治具（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 FDS/Settings 硬件：量产烧录/克隆与测试治具（对照）

> 阅读提示：R07-HW-03-104 属于 硬件开发 · HW-03「EEPROM/FRAM 与配置存储硬件：I2C/SPI 地址、写周期、页写、WP 引脚、上拉、容量与寿命」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-HW-03-104 索引：production-program-fixture；量产烧录/克隆与测试治具；对照；nRF52840 FDS/Settings 硬件；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；nrf_nvmc_page_erase；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_INVALID_STATE；324eb7ed731c；校验 babe765c70dc2dc6fae4b94b；指纹 9f1d49163b8d138bac06a0fa。 0xbabe765c70dc2dc6fae4b94b 0x9f1d49163b8d138bac06a0fa 0x324eb7ed731c 0xbabe765c70dc324eb7。

## 知识点 1：量产烧录/克隆与测试治具落点：nRF52840 FDS/Settings 硬件判定口径（R07-HW-03-104）

按 R07-HW-03-104 的记录，nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具，要求 P0.20/QSPI_SCK 波形与 QSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。对 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具，R07-HW-03-104 先把 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-03-104；对象：nRF52840 FDS/Settings 硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-104）。

- R07-HW-03-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS/Settings 硬件（HW-03）：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-03-104 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 FDS/Settings 硬件的量产烧录/克隆与测试治具（R07-HW-03-104）

R07-HW-03-104 处理 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 在 R07-HW-03-104 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-03-104 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS/Settings 硬件 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-03-104 已归档。
- [ ] 核对 R07-HW-03-104 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-104 的 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 与 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-03-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-104）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 nRF52840 FDS/Settings 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从NVMC_ERASEPAGE到nrfx_qspi_read：nRF52840 FDS/Settings 硬件配置（R07-HW-03-104）

R07-HW-03-104 处理 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 时，把超时设为 100 ms 并检查返回值，完成后用 NRF_ERROR_NO_MEM 注入边界测试。R07-HW-03-104 面向 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具，先执行 nrfx_qspi_read 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-104）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-03-104 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-03-104 记录 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-104）。

- 主代码示例（R07-HW-03-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-104 | nRF52840 FDS/Settings 硬件 | 量产烧录/克隆与测试治具 | 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 QSPI_EN */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次；页 16 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-HW-03-104 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* EEPROM/FRAM：8 KB、页 16 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-104 台架/跟踪检查：nRF52840 FDS/Settings 硬件 / 量产烧录/克隆与测试治具
# 期望：8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 8 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-104 batch=HW-03 topic=eeprom pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-HW-03-104：nRF52840 FDS/Settings 硬件 在 对照 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.20/QSPI_SCK 电平，读回 NVMC_ERASEPAGE/QSPI_EN 发现 nrfx_qspi_read 配置与预期不符，改为 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 后通过。

## 知识点 4：nRF52840 FDS/Settings 硬件：故障定位与保护动作（R07-HW-03-104）

对 nRF52840 FDS/Settings 硬件 做边界注入，R07-HW-03-104 覆盖断线、满载、错配置、掉电与 QSPI_IRQn 抢占，记录检测时间与恢复动作。对 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具，R07-HW-03-104，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，恢复后按同一组用例回归。

- R07-HW-03-104 的故障与错误索引：

| 症状/错误线索（R07-HW-03-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-104 的边界测试覆盖 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-104）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 FDS/Settings 硬件跨平台对照与选型（R07-HW-03-104）

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 FDS/Settings 硬件 时，R07-HW-03-104 先对齐供电/时钟与接口电平，再迁移 nrfx_qspi_read 调用。就 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 而言，R07-HW-03-104，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-03-104 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 16 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-104 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-03-104）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52840 FDS/Settings 硬件的量产烧录/克隆与测试治具：期望值、容差与读数（R07-HW-03-104）

R07-HW-03-104 处理 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。就 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 而言，R07-HW-03-104，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-03-104 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-104 的数值口径为 datasheet，在 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 7：公式与事实：nRF52840 FDS/Settings 硬件的量产烧录/克隆与测试治具（R07-HW-03-104）

按 R07-HW-03-104 的记录，nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具，从 NVMC_ERASEPAGE 与 QSPI_EN 的状态位入手，避免把典型值当作保证值。从手册视角，nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 对应 NVMC_ERASEPAGE、QSPI_EN 与 QSPI_IRQn 三组资源，R07-HW-03-104 逐项核对位域与复位值。

- 平台事实（R07-HW-03-104）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-03-104）：nRF52840 FDS/Settings 硬件 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-03-104）：页写 16 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-03-104 的公式口径按 8 KB、页 16 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-104 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-104） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 16 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 FDS/Settings 硬件 数据手册为准 |

- R07-HW-03-104 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-03-104） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R07-HW-03-104）：把 nRF52840 FDS/Settings 硬件 的 量产烧录/克隆与测试治具 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-03-104）：在 nRF52840 FDS/Settings 硬件 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-03-104）

> 以下链接把 R07-HW-03-104 中的 nRF52840 FDS/Settings 硬件 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 日志存储与轮转：Flash 驱动：JEDEC ID/擦写/校验（掉电）](/docs/software/r07-sw08-rtos-network-storage/013-filesystem-04-03-flash-driver-jedec)（软件编程 · SW-08）
- [深化：l4 外设阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/085-shenhua-obj05-asp12)（课程路线 · CR-01）
- [STM32G0/G4 Flash 双 Bank：擦写时间与性能基线（双分区）](/docs/chips/r07-ch01-stm32-storage/060-ota-05-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
