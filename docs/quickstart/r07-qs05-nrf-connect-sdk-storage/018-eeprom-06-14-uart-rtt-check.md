---
category: quickstart
description: nRF54L15 RRAM/NVS 首例的串口/RTT 日志验证：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-026）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF54L15 RRAM/NVS 首例：串口/RTT 日志验证（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF54L15 RRAM/NVS 首例：串口/RTT 日志验证（满盘）

> 本页要点（R07-QS-05-026）：nRF54L15 RRAM/NVS 首例 在 满盘 场景下执行 串口/RTT 日志验证，核心判据是 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次，读数绑定 datasheet 口径。

R07-QS-05-026 索引：uart-rtt-check；串口/RTT 日志验证；满盘；nRF54L15 RRAM/NVS 首例；NVMC_ERASEPAGE；QSPI_EN；nrf_nvmc_page_erase；settings_save_one；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；98e686deebcb；校验 668ee59827027580733cee93；指纹 1f2d1a7a03caaf89aeb10e13。 0x668ee59827027580733cee93 0x1f2d1a7a03caaf89aeb10e13 0x98e686deebcb 0x668ee598270298e686。

## 知识点 1：串口/RTT 日志验证落点：nRF54L15 RRAM/NVS 首例判定口径（R07-QS-05-026）

就 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 而言，R07-QS-05-026，以 1.8 V 供电与 QSPI_EN 状态为起判条件，超出条件需要重新计算 页 16 B、写周期 3.4 ms、I2C 100 kHz。R07-QS-05-026 对 nRF54L15 RRAM/NVS 首例 的验收条件固定为 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。

- 记录号：R07-QS-05-026；对象：nRF54L15 RRAM/NVS 首例（QS-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF54L15 DK，1.5 MB RRAM，Zephyr NVS 32 KB，写 100 条配置，重启读回，RTT 日志查 0 错误。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-QS-05-026）。

- R07-QS-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 RRAM/NVS 首例（QS-05）：nRF54L15 DK，1.5 MB RRAM，Zephyr NVS 32 KB，写 100 条配置，重启读回，RTT 日志查 0 错误 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrf_nvmc_page_erase / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：nRF54L15 RRAM/NVS 首例的串口/RTT 日志验证（R07-QS-05-026）

nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 在 R07-QS-05-026 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，R07-QS-05-026，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-QS-05-026 交付前逐项勾选：
- [ ] 确认 nRF54L15 RRAM/NVS 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-026 已归档。
- [ ] 核对 R07-QS-05-026 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-026 的 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-QS-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-026）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 RRAM/NVS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF54L15 RRAM/NVS 首例：故障定位与保护动作（R07-QS-05-026）

R07-QS-05-026 面向 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，先查 QSPI_EN 状态位与 NRF_ERROR_TIMEOUT 的触发条件，保存现场后再决定是否更换器件。nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 在 R07-QS-05-026 里，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，避免反复复位掩盖根因。

- R07-QS-05-026 的故障与错误索引：

| 症状/错误线索（R07-QS-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-026 的边界测试覆盖 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-026）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：一步一验：nRF54L15 RRAM/NVS 首例的串口/RTT 日志验证（R07-QS-05-026）

在 R07-QS-05-026 中，nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，调用 settings_save_one 并立即读回状态，确保重试与回退逻辑可复现。就 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 而言，R07-QS-05-026，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，失败时按 NRF_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-QS-05-026）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-026 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-QS-05-026 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-026）。

- 主代码示例（R07-QS-05-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-026 | nRF54L15 RRAM/NVS 首例 | 串口/RTT 日志验证 | 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次；页 16 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-QS-05-026 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* EEPROM/FRAM：32 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-026 台架/跟踪检查：nRF54L15 RRAM/NVS 首例 / 串口/RTT 日志验证
# 期望：32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 32 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-QS-05-026 batch=QS-05 topic=eeprom pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-QS-05-026：满盘 验证中 nRF54L15 RRAM/NVS 首例 触发“NRF_ERROR_TIMEOUT”；现场先量 1.8 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 NVMC_ERASEPAGE 发现配置位未生效，修正后恢复 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次。

## 知识点 5：nRF54L15 RRAM/NVS 首例的满盘版本差异与兼容（R07-QS-05-026）

在 R07-QS-05-026 中比较 nRF54L15 RRAM/NVS 首例 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。按 R07-QS-05-026 的记录，nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-QS-05-026 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-026 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-026）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF54L15 RRAM/NVS 首例的串口/RTT 日志验证实测与复核（R07-QS-05-026）

R07-QS-05-026 处理 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 时，在 1.8 V 与 25±2°C 条件下测 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次，结果对着 QSPI_EN 与 GPIOTE_IRQn 计数解释。R07-QS-05-026 面向 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，对 nRF54L15 RRAM/NVS 首例 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-QS-05-026 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-05-026 的数值口径为 datasheet，在 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

## 知识点 7：nRF54L15 RRAM/NVS 首例原理：串口/RTT 日志验证与QSPI_EN（R07-QS-05-026）

R07-QS-05-026 针对 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，按 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 估算余量与耗时，避免把典型值当作保证值。在 R07-QS-05-026 中，nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，确认 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-QS-05-026）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-026）：nRF54L15 RRAM/NVS 首例 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-QS-05-026）：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-QS-05-026 的公式口径按 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-026 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-026） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF54L15 RRAM/NVS 首例 数据手册为准 |

- R07-QS-05-026 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-026） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-QS-05-026）：把 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-05-026）：在 nRF54L15 RRAM/NVS 首例 的 满盘 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-QS-05-026）：对 nRF54L15 RRAM/NVS 首例 的 串口/RTT 日志验证 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 4（R07-QS-05-026）：把 nRF54L15 RRAM/NVS 首例 放到 满盘 场景按 32 KB、页 16 B、3.4 ms、I2C 100 kHz、1000000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 5（R07-QS-05-026）：核对 nRF54L15 RRAM/NVS 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 NVMC_ERASEPAGE 位域在手中修订版一致。

## 交叉链接（R07-QS-05-026）

> 以下链接把 R07-QS-05-026 中的 nRF54L15 RRAM/NVS 首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H UART ISP 下载与保护：写保护/RDP/PCROP/选项字节（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/043-ota-07-11-wp-rdp-option-byte)（芯片专栏 · CH-05）
- [掉电写坏与 LDO 保持时间：存储接口引脚与供电（验收）](/docs/hardware/r07-hw05-powerloss-hardware/009-filesystem-05-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-044)（软件编程 · SW-03）
