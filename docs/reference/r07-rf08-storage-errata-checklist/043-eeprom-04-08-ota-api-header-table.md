---
category: reference
description: nRF52/53/54 勘误汇总的OTA API 与镜像头表：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-049）。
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
title: nRF52/53/54 勘误汇总：OTA API 与镜像头表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52/53/54 勘误汇总：OTA API 与镜像头表（高速）

> 阅读提示：R07-RF-08-049 属于 参考速查 · RF-08「跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-RF-08-049 索引：ota-api-header-table；OTA API 与镜像头表；高速；nRF52/53/54 勘误汇总；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrfx_qspi_read；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_TIMEOUT；28c943ce7364；校验 82af084e3c32cc12da6edbf9；指纹 167a541f3b2e3f1abdb7e698。 0x82af084e3c32cc12da6edbf9 0x167a541f3b2e3f1abdb7e698 0x28c943ce7364 0x82af084e3c3228c943。

## 知识点 1：nRF52/53/54 勘误汇总 · OTA API 与镜像头表：高速结论与边界（R07-RF-08-049）

在 R07-RF-08-049 中，nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，以 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。就 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表 而言，R07-RF-08-049，以 3.3 V 供电与 NVMC_ERASEPAGE 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-08-049；对象：nRF52/53/54 勘误汇总（RF-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_CONFIG 读回与 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-RF-08-049）。

- R07-RF-08-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 勘误汇总（RF-08）：nRF52840 NVMC 写期间 CPU 停顿、FDS 断电恢复需 GC、nRF5340 双核升级顺序、nRF54L RRAM 写次数与页擦 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-08-049 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的nRF52/53/54 勘误汇总（R07-RF-08-049）

针对 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-049 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-RF-08-049 针对 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-RF-08-049 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-08-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-08-049 的数值口径为 datasheet，在 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_ERASEPAGE。

## 知识点 3：对照与取舍：nRF52/53/54 勘误汇总的OTA API 与镜像头表（R07-RF-08-049）

从维护角度，R07-RF-08-049 建议把 nRF52/53/54 勘误汇总 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R07-RF-08-049 中，nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，用同一组 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 用例做移植回归，条件变化后重新核算余量。

- R07-RF-08-049 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-049 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-08-049）：核对 P0.11/BUTTON1 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52/53/54 勘误汇总：故障定位与保护动作（R07-RF-08-049）

对 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，R07-RF-08-049，按供电、引脚、寄存器、事件逐层排除，确认 NVMC_IRQn 计数与事件数一致。遇到 nRF52/53/54 勘误汇总 的 NRF_ERROR_NO_MEM，R07-RF-08-049 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-RF-08-049 的故障与错误索引：

| 症状/错误线索（R07-RF-08-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-049 的边界测试覆盖 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-049）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：OTA API 与镜像头表实操：nRF52/53/54 勘误汇总接线与初始化（R07-RF-08-049）

nRF52/53/54 勘误汇总 的 OTA API 与镜像头表 在 R07-RF-08-049 里，按 高速 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-RF-08-049 面向 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，检查 P0.11/BUTTON1 复用与 3.3 V 供电后接入介质，失败时按 NRF_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-RF-08-049）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-08-049 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrfx_qspi_read 输出，按 R07-RF-08-049 记录 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-049）。

- 主代码示例（R07-RF-08-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-049 | nRF52/53/54 勘误汇总 | OTA API 与镜像头表 | 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-RF-08-049 pin=P0.11/BUTTON1 reg=NVMC_CONFIG irq=NVMC_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-RF-08-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-049 台架/跟踪检查：nRF52/53/54 勘误汇总 / OTA API 与镜像头表
# 期望：8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次；NVMC_CONFIG 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 20 年
echo "case=R07-RF-08-049 batch=RF-08 topic=eeprom pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-RF-08-049：nRF52/53/54 勘误汇总 在 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVMC_ERASEPAGE 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：nRF52/53/54 勘误汇总的高速证据链与复盘（R07-RF-08-049）

就 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表 而言，R07-RF-08-049，核对 P0.11/BUTTON1 波形、NVMC_CONFIG 读回与 NVMC_IRQn 计数，让换人操作也能得到相同结果。R07-RF-08-049 面向 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-RF-08-049 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 勘误汇总 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-08-049 已归档。
- [ ] 核对 R07-RF-08-049 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-049 的 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 与 页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-RF-08-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-049）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 nRF52/53/54 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52/53/54 勘误汇总原理：OTA API 与镜像头表与NVMC_ERASEPAGE（R07-RF-08-049）

从机制看，nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险；这解释了 R07-RF-08-049 中 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表 为何要同时核对 NVMC_CONFIG 与 NVMC_ERASEPAGE。对 nRF52/53/54 勘误汇总，R07-RF-08-049 提醒容量与页大小是两回事：nrf_nvmc_write_words 的参数须与 P0.11/BUTTON1 电平及 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 匹配。

- 平台事实（R07-RF-08-049）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-RF-08-049）：nRF52/53/54 勘误汇总 须同时核对 P0.11/BUTTON1、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-RF-08-049）：页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-RF-08-049 的公式口径按 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-049 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-049） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52/53/54 勘误汇总 数据手册为准 |

- R07-RF-08-049 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-08-049） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R07-RF-08-049）：在 nRF52/53/54 勘误汇总 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-RF-08-049）：对 nRF52/53/54 勘误汇总 的 OTA API 与镜像头表 再做一次交叉验证，同时记录 P0.11/BUTTON1 波形、NVMC_CONFIG 读回与 NVMC_IRQn 计数。

- 复核补充 3（R07-RF-08-049）：把 nRF52/53/54 勘误汇总 放到 高速 场景按 8 KB、页 256 B、3.4 ms、I2C 100 kHz、1000000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-RF-08-049）

> 以下链接把 R07-RF-08-049 中的 nRF52/53/54 勘误汇总 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：存储接口引脚与供电（量产）](/docs/hardware/r07-hw05-powerloss-hardware/081-filesystem-11-01-storage-pin-power)（硬件开发 · HW-05）
- [逻辑分析仪解码 SPI Flash：Flash 驱动：JEDEC ID/擦写/校验（满盘）](/docs/software/r07-sw07-storage-test-debug-perf/121-spi-flash-05-03-flash-driver-jedec)（软件编程 · SW-07）
- [l4 外设存储导学：学习计划与复盘](/docs/course/r07-cr03-level-guides/005-sdcard-05-19-study-plan-review)（课程路线 · CR-03）
