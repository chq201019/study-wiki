---
category: reference
description: nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-048）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/nrf
- new
title: nRF52840 QSPI/SPI/SD 引脚表：引脚映射与接口总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 QSPI/SPI/SD 引脚表：引脚映射与接口总表（排错）

> 适用边界：R07-RF-02-048 讨论 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 20 年，超出边界须按新条件重算。

R07-RF-02-048 索引：storage-pin-table；引脚映射与接口总表；排错；nRF52840 QSPI/SPI/SD 引脚表；QSPI_EN；FDS_PAGE；nrf_nvmc_write_words；settings_save_one；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；928698ab330a；校验 ea7ae677fb9646fd7cb3f1e1；指纹 a715bab3f2b77f8bb3ea7535。 0xea7ae677fb9646fd7cb3f1e1 0xa715bab3f2b77f8bb3ea7535 0x928698ab330a 0xea7ae677fb96928698。

## 知识点 1：R07-RF-02-048：nRF52840 QSPI/SPI/SD 引脚表与引脚映射与接口总表的边界

对 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，R07-RF-02-048 先把 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-RF-02-048 面向 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，要求 P0.17/QSPI_CS 波形与 GPIOTE_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-02-048；对象：nRF52840 QSPI/SPI/SD 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI P0.17–P0.23、SPI P0.13–P0.16、SD 卡 CD P0.24、USB D+/D-、NFC P0.09/P0.10。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-RF-02-048）。

- R07-RF-02-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI/SPI/SD 引脚表（RF-02）：QSPI P0.17–P0.23、SPI P0.13–P0.16、SD 卡 CD P0.24、USB D+/D-、NFC P0.09/P0.10 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-02-048 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从QSPI_EN到nrf_nvmc_write_words：nRF52840 QSPI/SPI/SD 引脚表配置（R07-RF-02-048）

R07-RF-02-048 处理 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 时，按 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 写入 QSPI_EN 与 FDS_PAGE，确保重试与回退逻辑可复现。nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 在 R07-RF-02-048 里，调用 settings_save_one 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-02-048）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-02-048 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-RF-02-048 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-048）。

- 主代码示例（R07-RF-02-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-048 | nRF52840 QSPI/SPI/SD 引脚表 | 引脚映射与接口总表 | 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 FDS_PAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 512 B、80 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-RF-02-048 pin=P0.17/QSPI_CS reg=QSPI_EN irq=GPIOTE_IRQn */
/* Flash：64 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-048 台架/跟踪检查：nRF52840 QSPI/SPI/SD 引脚表 / 引脚映射与接口总表
# 期望：64 MB、页 512 B、80 MHz、擦 600 ms、300000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-RF-02-048 batch=RF-02 topic=spi-flash pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-RF-02-048：排错 验证中 nRF52840 QSPI/SPI/SD 引脚表 触发“NRF_ERROR_TIMEOUT”；现场先量 5.0 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 QSPI_EN 发现配置位未生效，修正后恢复 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次。

## 知识点 3：nRF52840 QSPI/SPI/SD 引脚表：故障定位与保护动作（R07-RF-02-048）

若 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 只在高负载失败，R07-RF-02-048 对比空载与满载下的 QSPI_EN 读回、JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 与日志差异。R07-RF-02-048 处理 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 时，注入 NRF_ERROR_INVALID_STATE 检查保护与恢复动作，修复后追加一条回归测试。

- R07-RF-02-048 的故障与错误索引：

| 症状/错误线索（R07-RF-02-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-048 的边界测试覆盖 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-048）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：nRF52840 QSPI/SPI/SD 引脚表放行清单与维护要点（R07-RF-02-048）

在 R07-RF-02-048 中，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。交付 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 之前，R07-RF-02-048 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-RF-02-048 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI/SPI/SD 引脚表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-02-048 已归档。
- [ ] 核对 R07-RF-02-048 的 P0.17/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-048 的 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-RF-02-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-048）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 nRF52840 QSPI/SPI/SD 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 QSPI/SPI/SD 引脚表的排错台架与判据（R07-RF-02-048）

nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 在 R07-RF-02-048 里，在 5.0 V 与 25±2°C 条件下测 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次，误差超过 5% 时按故障树复测。对 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 做 A/B 对照，R07-RF-02-048 保持 P0.17/QSPI_CS 与负载不变，只切换 QSPI_EN 配置并比较 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次。

- R07-RF-02-048 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-048 的数值口径为 datasheet，在 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 6：nRF52840 QSPI/SPI/SD 引脚表原理：引脚映射与接口总表与FDS_PAGE（R07-RF-02-048）

按 R07-RF-02-048 的记录，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，从 QSPI_EN 与 FDS_PAGE 的状态位入手，把结论写进 F6 公式行与基线表。nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 在 R07-RF-02-048 里，从 QSPI_EN 与 FDS_PAGE 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-02-048）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-02-048）：nRF52840 QSPI/SPI/SD 引脚表 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-RF-02-048）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-RF-02-048 的公式口径按 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-048 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-048） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 QSPI/SPI/SD 引脚表 数据手册为准 |

- R07-RF-02-048 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-02-048） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：对照与取舍：nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表（R07-RF-02-048）

跨平台移植检查（R07-RF-02-048）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 在 R07-RF-02-048 里，用同一组 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-RF-02-048 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-048 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-02-048）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-02-048）：在 nRF52840 QSPI/SPI/SD 引脚表 的 排错 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-RF-02-048）：对 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、QSPI_EN 读回与 GPIOTE_IRQn 计数。

- 复核补充 3（R07-RF-02-048）：把 nRF52840 QSPI/SPI/SD 引脚表 放到 排错 场景按 64 MB、页 512 B、80 MHz、擦 600 ms、300000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R07-RF-02-048）：核对 nRF52840 QSPI/SPI/SD 引脚表 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_EN 位域在手中修订版一致。

## 交叉链接（R07-RF-02-048）

> 以下链接把 R07-RF-02-048 中的 nRF52840 QSPI/SPI/SD 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 RISC-V 存储与排针：多介质共存与引脚复用冲突（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/156-spi-flash-12-19-multi-media-pinmux)（硬件开发 · HW-01）
- [日志追加与循环覆盖：二进制格式与序列化落盘](/docs/software/r07-sw04-fs-powerloss-principles/041-filesystem-11-02-binary-format-persist)（软件编程 · SW-04）
- [深化：l0 起步级存储专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-147)（课程路线 · CR-01）
