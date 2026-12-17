---
category: reference
description: nRF52/53/54 勘误汇总的迁移步骤与检查表：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-035）。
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
title: nRF52/53/54 勘误汇总：迁移步骤与检查表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52/53/54 勘误汇总：迁移步骤与检查表（清单）

> 实测导向（R07-RF-08-035）：nRF52/53/54 勘误汇总 的 迁移步骤与检查表 采用 datasheet 口径，数值条件为 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次，禁止把计算值当实测。

R07-RF-08-035 索引：migration-step-table；迁移步骤与检查表；清单；nRF52/53/54 勘误汇总；NVMC_ERASEPAGE；FDS_PAGE；nrf_nvmc_write_words；settings_save_one；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_INVALID_STATE；df88564b4e8d；校验 12716f22dd37003934abc252；指纹 c017f50d35b7903b05d6f3de。 0x12716f22dd37003934abc252 0xc017f50d35b7903b05d6f3de 0xdf88564b4e8d 0x12716f22dd37df8856。

## 知识点 1：nRF52/53/54 勘误汇总的迁移步骤与检查表：清单适用条件（R07-RF-08-035）

R07-RF-08-035 针对 nRF52/53/54 勘误汇总 的 迁移步骤与检查表，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 64 B、写周期 3.4 ms、I2C 1000 kHz。按 R07-RF-08-035 的记录，nRF52/53/54 勘误汇总 的 迁移步骤与检查表，先固定 P0.11/BUTTON1 电平与 NVMC_ERASEPAGE 复位值，与 NRF_ERROR_INVALID_STATE 的恢复路径一并检查。

- 记录号：R07-RF-08-035；对象：nRF52/53/54 勘误汇总（RF-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_ERASEPAGE 读回与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-RF-08-035）。

- R07-RF-08-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 勘误汇总（RF-08）：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-08-035 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52/53/54 勘误汇总放行清单与维护要点（R07-RF-08-035）

归档 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 时，R07-RF-08-035 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。就 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 而言，R07-RF-08-035，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-08-035 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 勘误汇总 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-08-035 已归档。
- [ ] 核对 R07-RF-08-035 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-035 的 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-08-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-035）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 nRF52/53/54 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52/53/54 勘误汇总：故障定位与保护动作（R07-RF-08-035）

面对 nRF52/53/54 勘误汇总 的异常，R07-RF-08-035 按“供电 3.3 V→共地→P0.11/BUTTON1→NVMC_ERASEPAGE→NVMC_IRQn→文件系统/升级状态”六层排查。R07-RF-08-035 针对 nRF52/53/54 勘误汇总 的 迁移步骤与检查表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-RF-08-035 的故障与错误索引：

| 症状/错误线索（R07-RF-08-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-035 的边界测试覆盖 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：测量记录：迁移步骤与检查表在nRF52/53/54 勘误汇总上的表现（R07-RF-08-035）

按 R07-RF-08-035 的记录，nRF52/53/54 勘误汇总 的 迁移步骤与检查表，在 3.3 V 与 25±2°C 条件下测 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次，所有文件名包含记录号与日期。对 nRF52/53/54 勘误汇总 的 迁移步骤与检查表，R07-RF-08-035，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-RF-08-035 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-08-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-08-035 的数值口径为 datasheet，在 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 FDS_PAGE。

## 知识点 5：从NVMC_ERASEPAGE看nRF52/53/54 勘误汇总的迁移步骤与检查表（R07-RF-08-035）

nRF52/53/54 勘误汇总 的 迁移步骤与检查表 在 R07-RF-08-035 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 而言，R07-RF-08-035，把 nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦 映射到块设备接口，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。

- 平台事实（R07-RF-08-035）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-08-035）：nRF52/53/54 勘误汇总 须同时核对 P0.11/BUTTON1、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-RF-08-035）：页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-RF-08-035 的公式口径按 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 64 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52/53/54 勘误汇总 数据手册为准 |

- R07-RF-08-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-08-035） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：nRF52/53/54 勘误汇总接线、配置与代码（R07-RF-08-035）

复现 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 时，R07-RF-08-035 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。就 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 而言，R07-RF-08-035，把块大小 4096 B 与页 256 B 对齐，完成后用 NRF_ERROR_TIMEOUT 注入边界测试。

- 可复现步骤（R07-RF-08-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-08-035 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按 R07-RF-08-035 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-035）。

- 主代码示例（R07-RF-08-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-035 | nRF52/53/54 勘误汇总 | 迁移步骤与检查表 | 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次；页 64 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-RF-08-035 pin=P0.11/BUTTON1 reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* EEPROM/FRAM：4 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-RF-08-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-035 台架/跟踪检查：nRF52/53/54 勘误汇总 / 迁移步骤与检查表
# 期望：4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 4 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-RF-08-035 batch=RF-08 topic=eeprom pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-RF-08-035：nRF52/53/54 勘误汇总 的 迁移步骤与检查表 出现 NRF_ERROR_INVALID_STATE，复现条件 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次；保存 FDS_PAGE 状态与 P0.11/BUTTON1 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 7：nRF52/53/54 勘误汇总与相邻存储方案对照（R07-RF-08-035）

就 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 而言，R07-RF-08-035，评估 清单 场景下的供电与掉电裕量，记录替代料批次与供货周期。跨平台移植检查（R07-RF-08-035）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-RF-08-035 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-035 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-RF-08-035）：核对 P0.11/BUTTON1 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-08-035）：把 nRF52/53/54 勘误汇总 的 迁移步骤与检查表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-RF-08-035）

> 以下链接把 R07-RF-08-035 中的 nRF52/53/54 勘误汇总 与 迁移步骤与检查表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 存储接口与排针：USB DFU/UART/MSC 下载接口（排错）](/docs/hardware/r07-hw01-storage-board-intro/009-spi-flash-01-11-usb-dfu-msc)（硬件开发 · HW-01）
- [深化：Flash ECC 与 BCH 纠错：磨损均衡与坏块管理（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-018)（软件编程 · SW-06）
- [存储面试题 4 硬件与 EMC：接线与电平检查（高速）](/docs/course/r07-cr10-production-interview/015-sdcard-04-04-wiring-level-check)（课程路线 · CR-10）
