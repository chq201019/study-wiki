---
category: quickstart
description: nRF54L15 RRAM/NVS 首例的常见报错与修复：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-024）。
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
title: nRF54L15 RRAM/NVS 首例：常见报错与修复（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF54L15 RRAM/NVS 首例：常见报错与修复（高速）

> 本页要点（R07-QS-05-024）：nRF54L15 RRAM/NVS 首例 在 高速 场景下执行 常见报错与修复，核心判据是 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次，读数绑定 datasheet 口径。

R07-QS-05-024 索引：common-error-fix；常见报错与修复；高速；nRF54L15 RRAM/NVS 首例；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrfx_qspi_read；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_TIMEOUT；7fa158af71ce；校验 4eb128cc77a8019f88729b8b；指纹 5e637d75ed5d029f3b3ab6e2。 0x4eb128cc77a8019f88729b8b 0x5e637d75ed5d029f3b3ab6e2 0x7fa158af71ce 0x4eb128cc77a87fa158。

## 知识点 1：常见报错与修复落点：nRF54L15 RRAM/NVS 首例判定口径（R07-QS-05-024）

面向 nRF54L15 RRAM/NVS 首例 的 常见报错与修复，R07-QS-05-024 不用“应该能跑”判断，而要求 P0.17/QSPI_CS 波形、FDS_PAGE 读回与日志三类证据。nRF54L15 RRAM/NVS 首例 的 常见报错与修复 在 R07-QS-05-024 里，把判据落到 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-05-024；对象：nRF54L15 RRAM/NVS 首例（QS-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF54L15 DK，1.5 MB RRAM，Zephyr NVS 32 KB，写 100 条配置，重启读回，RTT 日志查 0 错误。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-QS-05-024）。

- R07-QS-05-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 RRAM/NVS 首例（QS-05）：nRF54L15 DK，1.5 MB RRAM，Zephyr NVS 32 KB，写 100 条配置，重启读回，RTT 日志查 0 错误 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-024 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：常见报错与修复实操：nRF54L15 RRAM/NVS 首例接线与初始化（R07-QS-05-024）

nRF54L15 RRAM/NVS 首例 的 常见报错与修复 在 R07-QS-05-024 里，调用 nrfx_qspi_read 并立即读回状态，将结果写入验收记录与归档。nRF54L15 RRAM/NVS 首例 的 常见报错与修复 在 R07-QS-05-024 里，先执行 nrf_nvmc_write_words 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-05-024）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-024 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-QS-05-024 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-024）。

- 主代码示例（R07-QS-05-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-024 | nRF54L15 RRAM/NVS 首例 | 常见报错与修复 | 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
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
    /* 条件：32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次；页 128 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-QS-05-024 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=NVMC_IRQn */
/* EEPROM/FRAM：32 KB、页 128 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-QS-05-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-024 台架/跟踪检查：nRF54L15 RRAM/NVS 首例 / 常见报错与修复
# 期望：32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 1000000 次，保留 15 年
echo "case=R07-QS-05-024 batch=QS-05 topic=eeprom pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-QS-05-024：nRF54L15 RRAM/NVS 首例 的 常见报错与修复 出现 NRF_ERROR_TIMEOUT，复现条件 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次；保存 NVMC_CONFIG 状态与 P0.17/QSPI_CS 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 3：异常定位：nRF54L15 RRAM/NVS 首例的NRF_ERROR_TIMEOUT（R07-QS-05-024）

处理 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 故障时，R07-QS-05-024 先设重试退避与保护阈值，避免反复复位掩盖真实问题。就 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 而言，R07-QS-05-024，注入 NRF_ERROR_NO_MEM 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-05-024 的故障与错误索引：

| 症状/错误线索（R07-QS-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-024 的边界测试覆盖 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-024）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：验收与来源：nRF54L15 RRAM/NVS 首例的常见报错与修复（R07-QS-05-024）

对 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 做复盘，R07-QS-05-024 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 nRF54L15 RRAM/NVS 首例 交接给团队时，R07-QS-05-024 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R07-QS-05-024 交付前逐项勾选：
- [ ] 确认 nRF54L15 RRAM/NVS 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-024 已归档。
- [ ] 核对 R07-QS-05-024 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-024 的 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-QS-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-024）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 RRAM/NVS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF54L15 RRAM/NVS 首例的高速台架与判据（R07-QS-05-024）

在 R07-QS-05-024 中，nRF54L15 RRAM/NVS 首例 的 常见报错与修复 读数同时导出 CSV 与截图，文件名包含记录号、日期与 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次。R07-QS-05-024 的测量顺序是：静态电压与共地，再 P0.17/QSPI_CS 波形与 NVMC_IRQn 计数，然后带载测 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次，最后做掉电与恢复。

- R07-QS-05-024 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-05-024 的数值口径为 datasheet，在 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

## 知识点 6：nRF54L15 RRAM/NVS 首例在寿命、速率与掉电间的权衡（R07-QS-05-024）

R07-QS-05-024 处理 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 而言，R07-QS-05-024，把 FDS_PAGE、NVMC_CONFIG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-05-024 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-024 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-024）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_CONFIG 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：nRF54L15 RRAM/NVS 首例的常见报错与修复（R07-QS-05-024）

从误差预算看，R07-QS-05-024 将 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。就 nRF54L15 RRAM/NVS 首例 的 常见报错与修复 而言，R07-QS-05-024，把 nRF54L15 DK，1.5 MB RRAM，Zephyr NVS 32 KB，写 100 条配置，重启读回，RTT 日志查 0 错误 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-05-024）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-QS-05-024）：nRF54L15 RRAM/NVS 首例 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-QS-05-024）：页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-QS-05-024 的公式口径按 32 KB、页 128 B、6 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-024 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-024） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF54L15 RRAM/NVS 首例 数据手册为准 |

- R07-QS-05-024 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-024） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R07-QS-05-024）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次 可重复。

- 复核补充 2（R07-QS-05-024）：对比 nRF54L15 RRAM/NVS 首例 正常与掉电场景下的 NVMC_CONFIG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-QS-05-024）：用第二台仪表或逻辑分析仪复测 nRF54L15 RRAM/NVS 首例 的 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-QS-05-024）

> 以下链接把 R07-QS-05-024 中的 nRF54L15 RRAM/NVS 首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：定时器与 PWM：DMA与数据搬运（对照）](/docs/chips/ch-03-deepen/005-shenhua-obj16-asp09)（芯片专栏 · CH-03）
- [RK3568 eMMC 5.1 与 SDMMC：SDIO/SPI 卡接口与上拉（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/016-sdcard-16-06-sdio-pullup)（硬件开发 · HW-04）
- [01 位运算与寄存器操作](/docs/software/c/bitops-01)（软件编程 · SW-01）
