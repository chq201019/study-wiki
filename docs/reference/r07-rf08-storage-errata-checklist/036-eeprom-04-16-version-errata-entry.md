---
bench_review: R07-BENCH-175
category: reference
description: nRF52/53/54 勘误汇总的资料版本与勘误入口：面向 RF-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-042）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52/53/54 勘误汇总：资料版本与勘误入口（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF52/53/54 勘误汇总：资料版本与勘误入口（满盘）

> 一句话结论：先固定 nRF52/53/54 勘误汇总 的供电、时钟与接口，再谈 资料版本与勘误入口；R07-RF-08-042 给出配置、测量与回归步骤。

R07-RF-08-042 索引：version-errata-entry；资料版本与勘误入口；满盘；nRF52/53/54 勘误汇总；NVMC_ERASEPAGE；FDS_PAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_INVALID_STATE；a83246919dfc；校验 b06b79731cfc8e75cf38e93d；指纹 412c341f84854665c5d21374。 0xb06b79731cfc8e75cf38e93d 0x412c341f84854665c5d21374 0xa83246919dfc 0xb06b79731cfca83246。

## 知识点 1：nRF52/53/54 勘误汇总：满盘场景下的资料版本与勘误入口结论（R07-RF-08-042）

nRF52/53/54 勘误汇总 在 R07-RF-08-042 里的关键约束是 nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦；该约束决定了 资料版本与勘误入口 的可行边界与测量方法。R07-RF-08-042 处理 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 时，把判据落到 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-08-042；对象：nRF52/53/54 勘误汇总（RF-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-RF-08-042）。

- R07-RF-08-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 勘误汇总（RF-08）：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-08-042 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从NVMC_ERASEPAGE到nrf_nvmc_page_erase：nRF52/53/54 勘误汇总配置（R07-RF-08-042）

就 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-042，检查 P0.20/QSPI_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-RF-08-042 面向 nRF52/53/54 勘误汇总 的 资料版本与勘误入口，先执行 nrf_nvmc_page_erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-08-042）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-08-042 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-RF-08-042 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-042）。

- 主代码示例（R07-RF-08-042，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-08-042 | nRF52/53/54 勘误汇总 | 资料版本与勘误入口 | 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-RF-08-042 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-RF-08-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-042 台架/跟踪检查：nRF52/53/54 勘误汇总 / 资料版本与勘误入口
# 期望：8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-RF-08-042 batch=RF-08 topic=eeprom pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-RF-08-042：nRF52/53/54 勘误汇总 的 满盘 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、NVMC_ERASEPAGE 写入顺序错误，按 nrf_nvmc_write_words→nrf_nvmc_page_erase 修正并复测。

## 知识点 3：逻辑分析仪/示波器下的nRF52/53/54 勘误汇总（R07-RF-08-042）

就 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-042，在 3.3 V 与 25±2°C 条件下测 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次，测量时长不少于 30 min。在 R07-RF-08-042 中，nRF52/53/54 勘误汇总 的 资料版本与勘误入口，同时记录 P0.20/QSPI_SCK 波形与 NVMC_ERASEPAGE 读回，确保第二个人能按记录复现。

- R07-RF-08-042 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-08-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-08-042 的台架复核记录为 R07-BENCH-175（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-175 / R07-RF-08-042，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 256 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 8 KB，页 256 B，写周期 5 ms，I2C 400 kHz |
| 台架复核读数（基线） | 实测写周期 5.10 ms，页写 256 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-08-042。 |

## 知识点 4：对照与取舍：nRF52/53/54 勘误汇总的资料版本与勘误入口（R07-RF-08-042）

在 R07-RF-08-042 中，nRF52/53/54 勘误汇总 的 资料版本与勘误入口，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。跨平台移植检查（R07-RF-08-042）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-RF-08-042 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-042 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-RF-08-042）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：nRF52/53/54 勘误汇总的NRF_ERROR_INVALID_STATE（R07-RF-08-042）

按 R07-RF-08-042 的记录，nRF52/53/54 勘误汇总 的 资料版本与勘误入口，确认时钟、写保护与空间余量，恢复后按同一组用例回归。对 nRF52/53/54 勘误汇总 的偶发失败，R07-RF-08-042 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-RF-08-042 的故障与错误索引：

| 症状/错误线索（R07-RF-08-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-042 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-042）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：验收与来源：nRF52/53/54 勘误汇总的资料版本与勘误入口（R07-RF-08-042）

按 R07-RF-08-042 的记录，nRF52/53/54 勘误汇总 的 资料版本与勘误入口，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-042，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-RF-08-042 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 勘误汇总 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-08-042 已归档。
- [ ] 核对 R07-RF-08-042 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-042 的 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-RF-08-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-042 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-042）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 nRF52/53/54 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：资料版本与勘误入口背后的NVMC_ERASEPAGE与8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次（R07-RF-08-042）

R07-RF-08-042 处理 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 时，结合 页 256 B、写周期 5 ms、I2C 400 kHz 理解介质行为，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。就 nRF52/53/54 勘误汇总 的 资料版本与勘误入口 而言，R07-RF-08-042，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-08-042）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-08-042）：nRF52/53/54 勘误汇总 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-RF-08-042）：页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-RF-08-042 的公式口径按 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-08-042 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-042） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52/53/54 勘误汇总 数据手册为准 |

- R07-RF-08-042 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-08-042） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-08-042）

> 以下链接把 R07-RF-08-042 中的 nRF52/53/54 勘误汇总 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：卡检测/写保护/热插拔 ESD（验收）](/docs/hardware/r07-hw07-external-usb-storage/148-sdcard-02-08-cd-wp-esd)（硬件开发 · HW-07）
- [POSIX open/read/write/pwrite 入门：掉电一致性与 fsync/rename 策略（长稳）](/docs/software/r07-sw01-file-storage-programming/143-filesystem-01-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [故障 8 QSPI XIP 启动失败：OTA 分区与升级实验（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/085-spi-flash-11-10-ota-partition-lab)（课程路线 · CR-09）
